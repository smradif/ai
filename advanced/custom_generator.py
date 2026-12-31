def custom_generator():
    yield 1
    yield 2
    yield 3

gen = custom_generator()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))