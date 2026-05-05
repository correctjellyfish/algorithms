"""
A simple priority queue
"""

from typing import Generic, List, TypeVar

T = TypeVar("T")


class PQueueEntry(Generic[T]):
    def __init__(self, item: T, priority: int):
        self.item: T = item
        self.priority: int = priority


class PriorityQueue(Generic[T]):
    """
    A priority queue, storing items with a priority in order

    Parameters
    ----------
    ascending : bool, default=True
        Whether higher priority should be placed earlier or later in the queue
    """

    def __init__(self, ascending: bool = True) -> None:
        self._items: List[PQueueEntry[T]] = []
        self._ascending: bool = ascending
        self._position = 0

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        self._position = 0
        return self

    def __next__(self):
        if self._position >= len(self):
            raise StopIteration
        it = self._items[self._position].item
        self._position += 1
        return it

    def _insert(self, new_item: PQueueEntry[T]) -> None:
        idx = 0
        for idx, it in enumerate(self._items):
            if not self._ascending and new_item.priority > it.priority:
                break
            if self._ascending and new_item.priority < it.priority:
                break
        else:
            idx = len(self._items)
        self._items.insert(idx, new_item)

    def insert(self, new_item: T, priority: int) -> None:
        """
        Insert a new element with a particular priority into the Queue
        """
        self._insert(PQueueEntry(new_item, priority))

    def _pop(self) -> PQueueEntry[T]:
        return self._items.pop(0)

    def pop(self) -> T:
        """
        Return the entry at the start of the queue
        """
        return self._pop().item

    def as_list(self) -> list[T]:
        """
        Get the items in the queue as a list
        """
        return [t.item for t in self._items]
