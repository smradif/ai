# Decouple from the actual implementation

from abc import ABC, abstractmethod
from collections import deque

class Command(ABC):
    @abstractmethod
    def execute(self):
        pass
    def undo(self):
        pass
    

class Cart:
    __items: list[str] = []
    
    def add_item(self, item: str):
        self.__items.append(item)
        print(f"Added item {item}")
        
    def remove_item(self, item: str):
        self.__items.remove(item)
        
class AddItemCommand(Command):
    def __init__(self, cart: Cart, item: str) -> None:
        self.__cart = cart
        self.__item = item
        
    def execute(self):
        self.__cart.add_item(item=self.__item)
    
    def undo(self):
        self.__cart.remove_item(item=self.__item)
        
        
class CartManager:
    def __init__(self) -> None:
        self.__stack = deque[Command]()
        
    def invoke(self, command: Command):
        self.__stack.append(command)
        command.execute()
        
    def undo_last(self):
        print("stack",self.__stack)
        if self.__stack:
          last_command = self.__stack.pop()
          last_command.undo()
          print("Undoing last action")
        else:
            print("Nothing to undo")
        
            
        
    
    