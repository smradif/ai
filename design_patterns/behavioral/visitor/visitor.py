from abc import ABC, abstractmethod


class CartItem(ABC):
    @abstractmethod
    def accept(self, visitor: "CartVisitor"):
        pass


class Book(CartItem):
    def __init__(self, title: str, price: float) -> None:
        self.__title = title
        self.__price = price

    def get_title(self):
        return self.__title

    def get_price(self):
        return self.__price

    def accept(self, visitor: "CartVisitor"):
        visitor.visit(self)


class Electronics(CartItem):
    def __init__(self, name: str, price: float, weight: float) -> None:
        self.__name = name
        self.__price = price
        self.__weight = weight

    def get_name(self):
        return self.__name

    def get_price(self):
        return self.__price

    def get_weight(self):
        return self.__weight

    def accept(self, visitor: "CartVisitor"):
        visitor.visit(self)


class CartVisitor(ABC):
    @abstractmethod
    def visit(self, item: CartItem):
        if isinstance(item, Book):
            print("Book")


class TaxCalculatorVisitor(CartVisitor):
    __total_tax: float = 0

    def visit(self, item: CartItem):
        if isinstance(item, Book):
            self.__total_tax += 0
        if isinstance(item, Electronics):
            self.__total_tax += self.__total_tax + item.get_price() * 0.2

    def get_total_tax(self):
        return self.__total_tax


class ShippingCalculatorVisitor(CartVisitor):
    __total_shipping: float = 0

    def visit(self, item: CartItem):
        if isinstance(item, Book):
            self.__total_shipping += 1.5
        if isinstance(item, Electronics):
            self.__total_shipping += item.get_weight() * 2

    def get_total_shipping(self):
        return self.__total_shipping
