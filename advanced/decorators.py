from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def authenticate(func: Callable[P, R]) -> Callable[P, R]:
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("Authenticating...")
        return func(*args, **kwargs)
    return wrapper


def cache(func: Callable[..., R]) -> Callable[..., R]:
    stored_results: dict[tuple[object, ...], R] = {}

    def wrapper(*args: object) -> R:
        if args not in stored_results:
            stored_results[args] = func(*args)
        return stored_results[args]
    return wrapper


@authenticate
@cache
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print(fib(10))

