# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Generic, TypeVar, Optional
from typing_extensions import override

from ._base_client import BasePage, PageInfo, BaseSyncPage, BaseAsyncPage

__all__ = ["SyncCursor", "AsyncCursor", "SyncCursorRuns", "AsyncCursorRuns", "SyncCursorAfter", "AsyncCursorAfter"]

_T = TypeVar("_T")


class SyncCursor(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    next_cursor: Optional[str] = None
    datasets: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        datasets = self.datasets
        if not datasets:
            return []
        return datasets

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_cursor = self.next_cursor
        if not next_cursor:
            return None

        return PageInfo(params={"cursor": next_cursor})


class AsyncCursor(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    next_cursor: Optional[str] = None
    datasets: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        datasets = self.datasets
        if not datasets:
            return []
        return datasets

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_cursor = self.next_cursor
        if not next_cursor:
            return None

        return PageInfo(params={"cursor": next_cursor})


class SyncCursorRuns(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    next_cursor: Optional[str] = None
    runs: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        runs = self.runs
        if not runs:
            return []
        return runs

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_cursor = self.next_cursor
        if not next_cursor:
            return None

        return PageInfo(params={"cursor": next_cursor})


class AsyncCursorRuns(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    next_cursor: Optional[str] = None
    runs: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        runs = self.runs
        if not runs:
            return []
        return runs

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_cursor = self.next_cursor
        if not next_cursor:
            return None

        return PageInfo(params={"cursor": next_cursor})


class SyncCursorAfter(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    last_id: Optional[str] = None
    has_more: Optional[bool] = None
    data: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def has_next_page(self) -> bool:
        has_more = self.has_more
        if has_more is not None and has_more is False:
            return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_id = self.last_id
        if not last_id:
            return None

        return PageInfo(params={"after": last_id})


class AsyncCursorAfter(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    last_id: Optional[str] = None
    has_more: Optional[bool] = None
    data: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def has_next_page(self) -> bool:
        has_more = self.has_more
        if has_more is not None and has_more is False:
            return False

        return super().has_next_page()

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_id = self.last_id
        if not last_id:
            return None

        return PageInfo(params={"after": last_id})
