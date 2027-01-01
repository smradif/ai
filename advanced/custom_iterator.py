class CustomIterator:
    def __init__(self, start: int, end: int) -> None:
        self.__current = start
        self.__end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.__current >= self.__end:
            raise StopIteration
        value = self.__current
        self.__current += 1
        return value


iter = CustomIterator(1, 5)
for num in iter:
    print(num)