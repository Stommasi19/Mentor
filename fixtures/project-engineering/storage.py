"""In-memory storage boundary for a disposable project exercise."""


class SubmissionStore:
    """Keep the operation ID for each append in this process."""

    def __init__(self) -> None:
        self.operation_ids: list[str] = []

    def save(self, operation_id: str) -> None:
        self.operation_ids.append(operation_id)
