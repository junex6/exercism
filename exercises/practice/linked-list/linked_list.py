_UNSET = object()


class Node:
    def __init__(self, value, next=None, previous=None):
        self._value = value
        self._next = next
        self._previous = previous

    def value(self):
        return self._value
            
    def next(self, next_node=_UNSET):
        if next_node is not _UNSET:
            self._next = next_node
        return self._next

    def previous(self, prev_node=_UNSET):
        if prev_node is not _UNSET:
            self._previous = prev_node
        return self._previous


class LinkedList:
    def __init__(self):
        self.length = 0
        self._head = None
        self._tail = None

    def __iter__(self):
        curr = self._head
        while curr is not None:
            yield curr.value()
            curr = curr.next()

    def __len__(self):
        return self.length

    def _insert_empty(self, node):
        self._head = node
        self._tail = node
        self.length = 1

    def _unlink(self, node):
        prev_node = node.previous()
        next_node = node.next()

        if prev_node is not None:
            prev_node.next(next_node)
        else:
            self._head = next_node

        if next_node is not None:
            next_node.previous(prev_node)
        else:
            self._tail = prev_node

        node.next(None)
        node.previous(None)
        self.length -= 1

    def push(self, value):
        new_node = Node(value)
        if self._head is None:
            self._insert_empty(new_node)
            return
        
        new_node.previous(self._tail)
        self._tail.next(new_node)
        self._tail = new_node
        self.length += 1

    def unshift(self, value):
        new_node = Node(value)
        if self._head is None:
            self._insert_empty(new_node)
            return

        new_node.next(self._head)
        self._head.previous(new_node)
        self._head = new_node
        self.length += 1

    def pop(self):
        if self._tail is None:
            raise IndexError("List is empty")
        tail = self._tail
        popped = tail.value()
        self._unlink(tail)
        return popped

    def shift(self):
        if self._head is None:
            raise IndexError("List is empty")
        head = self._head
        shifted = head.value()
        self._unlink(head)
        return shifted

    def delete(self, value):
        curr = self._head
        while curr is not None:
            if curr.value() == value:
                self._unlink(curr)
                return
            curr = curr.next()

        raise ValueError("Value not found")
