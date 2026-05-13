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


