import gc
import sys
from typing import Self

class Node:
    def __init__(self, name: str):
        self.__name = name
        self.__next = None
    def set_next(self, node: Self):
        self.__next = node

a = Node('A')
b = Node('B')

# print 2 becuase of ref in a and getrefcount
print("A ref count:", sys.getrefcount(a))

# print 2 becuase of ref in b and getrefcount
print("B ref count:", sys.getrefcount(b))

a.set_next(b)
b.set_next(a)
# print 3 becuase it is refernced in b
print("A ref count:", sys.getrefcount(a))

# print 3 becuase it is refernced in a
print("B ref count:", sys.getrefcount(b))

del a
del b

collected = gc.collect()

# Two objects are collected
print(collected)
