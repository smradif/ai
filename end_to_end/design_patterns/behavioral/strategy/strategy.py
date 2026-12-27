
from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @property
    @abstractmethod
    def get_payment_method(self) -> str:
        pass
    
    @abstractmethod
    def handle_payment(self, amount: float):
        pass
    
class DebitPayment(PaymentStrategy):
    
    @property
    def get_payment_method(self):
        return "debit"
    
    def handle_payment(self, amount: float):
        print(f"The amount: {amount} was paid by debit card")
        
    
class MasterPayment(PaymentStrategy):
    
    @property
    def get_payment_method(self):
        return "master"
    
    def handle_payment(self, amount: float):
        print(f"The amount: {amount} was paid by master card")
        
class VisaPayment(PaymentStrategy):
    
    @property
    def get_payment_method(self):
        return "visa"
    
    def handle_payment(self, amount: float):
        print(f"The amount: {amount} was paid by visa card")


class PaymentsManager:
    
    def __init__(self, strategy: PaymentStrategy) -> None:
        self.__strategy = strategy
        
    def set_payment_strategy(self, strategy: PaymentStrategy):
        self.__strategy = strategy
        
    def pay(self, amount: float):
        self.__strategy.handle_payment(amount=amount)