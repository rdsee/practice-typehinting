#List[T] - это дженерик-класс, где Т - параметр типа.

from typing import Sequence
def first[T](collection: Sequence[T]) -> T: #объявить можно любой буквой
    """возвращает первый элемент последовательности"""
    return collection[0]

#usage
num = first([1, 2, 3]) #mypy выведет тип инт
name = first(["alice", "bob"]) #mypy выведет тип строки

def concat[T: (str, bytes)](a: T, b: T) -> T:
    return a + b

result1 = concat("Hello, ", "world!")
result2 = concat(b"hello, ", b"world!")
result3 = concat(b"hello, ", b"world!")

class St[T]:
    def __init__(self) -> None:
        self.items: list[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T | None:
        return self.items.pop() if self.items else None

    def peek(self) -> T | None:
        return self.items[-1] if self.items else None

int_stack = St[int]()
int_stack.push(1)
int_stack.pop(2)
int_stack.peek('2')

str_stack = St[str]()
str_stack.push("Hello, world!")
str_value = str_stack.pop()
