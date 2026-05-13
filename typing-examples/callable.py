from typing import Callable

def apply_twice(func: Callable[[int, int],int], x: int) -> int:
    func(x, x)
    return func(x, x)

def example_1(a: int, b: int) -> int:
    ...

def example_2(a: str, b: str) -> str:
    ...

apply_twice(example_1, 3)
apply_twice(example_2, 2)

