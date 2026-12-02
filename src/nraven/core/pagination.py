"""Common ordering for cursor pagination."""

from enum import StrEnum


class SortOrder(StrEnum):
    """Direction in which to traverse a paginated list."""

    ASC = "asc"
    DESC = "desc"

    @property
    def after_operator(self) -> str:
        """SQL comparison for rows that follow the cursor."""
        return ">" if self is SortOrder.ASC else "<"
