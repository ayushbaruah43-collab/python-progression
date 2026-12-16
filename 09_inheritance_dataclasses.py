"""Level 2: inheritance, polymorphism, abstract classes, dataclasses."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
import math


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    def describe(self) -> str:
        return f"{type(self).__name__} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, r: float):
        self.r = r

    def area(self) -> float:
        return math.pi * self.r ** 2


class Rectangle(Shape):
    def __init__(self, w: float, h: float):
        self.w, self.h = w, h

    def area(self) -> float:
        return self.w * self.h


class Square(Rectangle):
    def __init__(self, side: float):
        super().__init__(side, side)


@dataclass(order=True)
class Student:
    name: str
    grade: int
    courses: list[str] = field(default_factory=list, compare=False)


if __name__ == "__main__":
    for shape in (Circle(2), Rectangle(3, 4), Square(5)):
        print(shape.describe())
    students = [Student("Zoe", 88), Student("Al", 95, ["math"])]
    print(sorted(students))
