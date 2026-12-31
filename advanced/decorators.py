def authenticate(func):
    def wrapper(*args, **kwargs):
        print("Authenticating...")
        return func(*args, **kwargs)
    return wrapper

def cache(func):
    stored_results = {}

    def wrapper(*args):
        if args not in stored_results:
            stored_results[args] = func(*args)
        return stored_results[args]
    return wrapper

@authenticate
@cache
def fib(n):
    if n < 2:
        return n
    return fib(n-1) + fib(n - 2)

print(fib(10))

