class Stack[T]:
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        """При пустом стеке вызывается ошибка IndexError."""
        if not self._items:
            raise IndexError("Стек пустой.")
        return self._items.pop()

    def peek(self) -> T:
        """При пустом стеке вызывается ошибка IndexError."""
        if not self._items:
            raise IndexError("Стек пустой.")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)
