from abc import ABC, abstractmethod


class Expression(ABC):
    @abstractmethod
    def interpret(self) -> int:
        pass


class NumberExpression(Expression):

    def __init__(self, number: int) -> None:
        self.__number = number

    def interpret(self):
        return self.__number


class AdditionExpression(Expression):

    def __init__(self, left: "Expression", right: "Expression") -> None:
        self.__left = left
        self.__right = right

    def interpret(self):
        return self.__left.interpret() + self.__right.interpret()


class MultiplicationExpression(Expression):

    def __init__(self, left: "Expression", right: "Expression") -> None:
        self.__left = left
        self.__right = right

    def interpret(self):
        return self.__left.interpret() * self.__right.interpret()
