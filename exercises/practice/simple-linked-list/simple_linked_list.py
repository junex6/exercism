from __future__ import annotations
from collections.abc import Iterable, Iterator
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class EmptyListException(Exception):
    """Raised when an operation requires a non-empty linked list."""
    
    def __init__(self, message: str = "The list is empty.") -> None:
        super().__init__(message)
        self.message: str = message


class Node(Generic[T]):
    """A single node in a singly linked list."""
    
    def __init__(self, value: T) -> None:
        self._value: T = value
        self._next: Optional[Node[T]] = None

    def value(self) -> T:
        return self._value

    def next(self, next_node: Optional[Node[T]] = None) -> Optional[Node[T]]:
        if next_node is not None:
            self._next = next_node
        return self._next


class LinkedList(Generic[T]):
    """Singly linked list supporting stack-style push/pop at the head."""
    
    def __init__(self, values: Optional[Iterable[T]] = None) -> None:
        self._head: Optional[Node[T]] = None
        self._size: int = 0
        if values is not None:
            for val in values:
                self.push(val)

    def __iter__(self) -> Iterator[T]:
        curr = self._head
        while curr is not None:
            yield curr.value()
            curr = curr.next()

    def __len__(self) -> int:
        return self._size
        
    def head(self) -> Node[T]:
        if self._head is None:
            raise EmptyListException()
        return self._head

    def push(self, value) -> None:
        """Insert a new value at the front of the list."""
        new_node = Node(value)
        new_node.next(self._head)
        self._head = new_node
        self._size += 1

    def pop(self) -> T:
        """Remove and return the value at the front of the list."""
        if self._head is None:
            raise EmptyListException()
        popped = self._head.value()
        self._head = self._head.next()
        self._size -= 1
        return popped

    def reversed(self) -> LinkedList[T]:
        """Return a new LinkedList with elements in reverse order."""
        reversed: LinkedList[T] = LinkedList()
        for val in self:
            reversed.push(val)
        return reversed
