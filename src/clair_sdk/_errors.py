from __future__ import annotations


class ClairError(Exception):
    """Everything this SDK raises."""


class ClairConnectionError(ClairError):
    """No answer: the network failed or the time ran out. The call may still have been billed."""


class ClairAPIError(ClairError):
    """The API answered with an error. Errors are not billed.

    Branch on `code`, such as `not_found` or `quota_exceeded`; the text of `detail` can change.
    Include `request_id` when you contact support.
    """

    def __init__(self, status: int, code: str, detail: str, request_id: str | None) -> None:
        super().__init__(f"{status} {code}: {detail}")
        self.status = status
        self.code = code
        self.detail = detail
        self.request_id = request_id
