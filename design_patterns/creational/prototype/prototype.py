# Handles the creation of complex or costly objects by creating one object and clone it when needed

from abc import ABC, abstractmethod
from typing import Self


class Shape(ABC):
    @abstractmethod
    def clone(self, color: str | None) -> Self:
        pass

    @abstractmethod
    def draw(self):
        pass


class Circle(Shape):
    def __init__(self, color: str) -> None:
        super().__init__()
        self.__color = color

    def clone(self, color: str | None):
        return Circle(color=color if color is not None else self.__color)

    def draw(self):
        print(f"Circle with color: {self.__color}")