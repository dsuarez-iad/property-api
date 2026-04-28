from typing import Optional, TypeVar

T = TypeVar("T")


def merge(request_val: Optional[T], existing_val: Optional[T], *, is_replace: bool) -> Optional[T]:
    """PUT semantics (is_replace=True): take request value as-is.
    PATCH semantics (is_replace=False): keep existing when request is None."""
    if is_replace:
        return request_val
    return request_val if request_val is not None else existing_val


def merge_list(request_val: Optional[list], existing_val: list, *, is_replace: bool) -> list:
    """PUT semantics (is_replace=True): replace with request value, default to empty list.
    PATCH semantics (is_replace=False): keep existing when request is None."""
    if is_replace:
        return request_val if request_val is not None else []
    return request_val if request_val is not None else existing_val
