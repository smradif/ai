from typing import Callable

label: Callable[[int], str] = lambda x: "even" if x % 2 == 0 else "odd"
print(label(21))

label2: Callable[[int], str] = lambda x: 'even' if x %2 == 0  else 'odd'
print(label2(21))

evens = list(filter(lambda x : x %2 == 0, [1,2,3,4,5,6,7]))
print(evens)

doubled = list(map(lambda x: x *2, [1,2,3,4,5,6]))
print(doubled)