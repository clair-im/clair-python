"""Writes src/clair_sdk/_generated.py from Clair's public OpenAPI specs, which llms.txt lists.

uv run scripts/generate.py
"""

import json
import keyword
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import httpx

SITE = "https://clair.im"
OUT = Path(__file__).parent.parent / "src/clair_sdk/_generated.py"
HEAD = """# Generated from https://clair.im/openapi by scripts/generate.py. Do not edit.
from __future__ import annotations

from collections.abc import Awaitable, Callable, Mapping, Sequence
from typing import Any, Literal, TypedDict

from typing_extensions import NotRequired
"""


def fetch(url: str) -> str:
    return httpx.get(url, timeout=30).raise_for_status().text


def pascal(text: str) -> str:
    return "".join(w[0].upper() + w[1:] for w in re.split(r"[/_-]", text) if w)


def snake(text: str) -> str:
    name = text.replace("-", "_")
    return f"{name}_" if keyword.iskeyword(name) else name


def doc(text: str, pad: str) -> str:
    lines = text.replace("\\", "\\\\").replace('"""', "'''").strip().split("\n")
    if len(lines) == 1 and not lines[0].endswith('"'):
        return f'{pad}"""{lines[0]}"""\n'
    return f'{pad}"""' + "\n".join(f"{pad}{x}".rstrip() for x in lines).lstrip() + f'\n{pad}"""\n'


class Types:
    """Response schemas as TypedDicts, each nested object under its own name."""

    def __init__(self) -> None:
        self.classes: dict[str, str] = {}

    def of(self, schema: dict[str, Any], name: str) -> str:
        if "const" in schema:
            return f"Literal[{schema['const']!r}]"
        if union := schema.get("anyOf") or schema.get("oneOf"):
            objects = sum(s.get("type") == "object" for s in union)
            parts = []
            for s in union:
                kind = s.get("properties", {}).get("type", {}).get("const", "")
                parts.append(self.of(s, name + pascal(kind) if objects > 1 else name))
            return " | ".join(dict.fromkeys(parts))
        kind = schema.get("type")
        if isinstance(kind, list):
            return " | ".join(dict.fromkeys(self.of({**schema, "type": k}, name) for k in kind))
        if kind == "array":
            return f"list[{self.of(schema.get('items', {}), name)}]"
        if kind == "object" and "properties" in schema:
            return self.typed_dict(schema, name)
        if kind == "object":
            return f"dict[str, {self.of(schema.get('additionalProperties') or {}, name)}]"
        # Clair may add values to a set, so an enum in an answer stays a plain string.
        plain = {"null": "None", "string": "str", "boolean": "bool", "integer": "int"}
        return {**plain, "number": "float"}.get(str(kind), "Any")

    def typed_dict(self, schema: dict[str, Any], name: str) -> str:
        required = set(schema.get("required", []))
        fields = {}
        for key, value in schema["properties"].items():
            hint = self.of(value, name + pascal(key))
            fields[key] = (hint if key in required else f"NotRequired[{hint}]", value)
        if all(k.isidentifier() and not keyword.iskeyword(k) for k in fields):
            body = "".join(
                f"    {k}: {hint}\n" + (doc(v["description"], "    ") if "description" in v else "")
                for k, (hint, v) in fields.items()
            )
            source = f"class {name}(TypedDict):\n{body or '    pass'}"
        else:
            items = ", ".join(f"{k!r}: {hint!r}" for k, (hint, _) in fields.items())
            source = f"{name} = TypedDict({name!r}, {{{items}}})\n"
        if self.classes.setdefault(name, source) != source:
            raise SystemExit(f"two different objects are both named {name}")
        return name


def param_type(p: dict[str, Any]) -> str:
    """The specs send flags, prices and JSON as strings; here they are values."""
    schema, name = p["schema"], p["name"]
    if name == "actions":
        return "Sequence[Mapping[str, Any]]"
    if "enum" in schema:
        return f"Literal[{', '.join(map(repr, schema['enum']))}]"
    if schema["type"] in ("integer", "number"):
        return "int" if schema["type"] == "integer" else "float"
    if schema["type"] == "boolean" or p["description"].startswith("`true`"):
        return "bool"
    return "float | str" if re.search(r"^(min|max)_|_ms$|^(width|height)$", name) else "str"


def method(name: str, path: str, get: dict[str, Any], response: str, *, is_async: bool) -> str:
    params = sorted(get["parameters"], key=lambda p: not p.get("required"))
    signature = "".join(
        f"        {snake(p['name'])}: {param_type(p)}"
        + (",\n" if p.get("required") else " | None = None,\n")
        for p in params
    )
    about = f"{get['summary']}: `GET {path}`\n\n{get['description']}\n\nArgs:\n"
    about += "\n".join(f"    {snake(p['name'])}: {p['description']}" for p in params)
    sent = ", ".join(f"{p['name']!r}: {snake(p['name'])}" for p in params)
    head, call = ("async def", "await self.get") if is_async else ("def", "self.get")
    return (
        f"    {head} {snake(name)}(\n        self,\n        *,\n{signature}    ) -> {response}:\n"
        f"{doc(about, '        ')}        return {call}({path!r}, {{{sent}}})\n"
    )


def main() -> None:
    urls = sorted(set(re.findall(rf"{SITE}/openapi/[\w-]+\.json", fetch(f"{SITE}/llms.txt"))))
    with ThreadPoolExecutor(8) as pool:
        specs = [json.loads(text) for text in pool.map(fetch, urls)]
    types = Types()
    groups: dict[str, list[tuple[str, str, dict[str, Any], str]]] = {}
    for spec in specs:
        for path, operation in spec["paths"].items():
            get = operation["get"]
            group, _, name = path.removeprefix("/v1/").partition("/")
            schema = get["responses"]["200"]["content"]["application/json"]["schema"]
            response = types.of(schema, f"{pascal(path.removeprefix('/v1/'))}Response")
            groups.setdefault(group, []).append((name, path, get, response))

    parts = [HEAD, *types.classes.values()]
    for is_async in (False, True):
        prefix = "Async" if is_async else ""
        getter = "Callable[..., Awaitable[Any]]" if is_async else "Callable[..., Any]"
        root = f"class {prefix}Endpoints:\n"
        root += '    """One method per endpoint, named after its path."""\n\n'
        attributes, methods = "", ""
        for group, calls in sorted(groups.items()):
            if calls[0][0] == "":
                [(_, path, get, response)] = calls
                methods += "\n" + method(group, path, get, response, is_async=is_async)
                continue
            body = "\n".join(method(*call, is_async=is_async) for call in calls)
            parts.append(
                f"class {prefix}{pascal(group)}:\n    def __init__(self, get: {getter}) -> None:\n"
                f"        self.get = get\n\n{body}"
            )
            attributes += f"        self.{snake(group)} = {prefix}{pascal(group)}(self.get)\n"
        define = "async def" if is_async else "def"
        root += f"    def __init__(self) -> None:\n{attributes}\n"
        root += (
            f"    {define} get(self, path: str, params: Mapping[str, Any] | None = None) -> Any:\n"
        )
        parts.append(root + "        raise NotImplementedError\n" + methods)
    OUT.write_text("\n\n".join(parts))
    print(
        f"{len(specs)} APIs, {sum(map(len, groups.values()))} endpoints, {len(types.classes)} types"
    )


if __name__ == "__main__":
    main()
