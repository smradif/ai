import weakref
from typing import Self

# Doesn't work with immutables like tuples
class Node:
    def __init__(self, name: str, next: weakref.ReferenceType[Self] | None = None) -> None:
        self.name = name
        self.next: weakref.ReferenceType[Self] | None = next


a = Node("A")
b = Node("B")
a.next = weakref.ref(b)
b.next = weakref.ref(a)

if __name__ == "__main__":
    print(f"A next node: {a.next().name}") # type: ignore
    print(f"B next node: {b.next().name}") # type: ignore

