from memory_profiler import profile

@profile
def test_function():
    a = [i for i in range(1000000)]
    b = [i * 2 for i in a]
    return b

if __name__ == "__main__":
    test_function()