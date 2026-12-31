import weakref

# Doesn't work with immutables like tuples
class Node:
    def __init__(cls, name: str):
        cls.name = name
        cls.next = None


a = Node("A")
b = Node("B")
a.next = weakref.ref(b)
b.next = weakref.ref(a)


print(f"A next node: {a.next().name}")
print(f"B next node: {b.next().name}")
