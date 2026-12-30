# Hide complex implementation and expose one interface to the client 

from abc import ABC, abstractmethod
from payment_gateway import USPaymentGateway, UKPaymentGateway


class PaymentAdapterBase(ABC):
    @abstractmethod
    def process_payment(self, amount: float):
        pass


class USPaymentAdapter(PaymentAdapterBase):

    def process_payment(self, amount: float):
        gateway = USPaymentGateway()
        gateway.make_payment(amount=amount, currency="USD")
        

class UKPaymentAdapter(PaymentAdapterBase):

    def process_payment(self, amount: float):
        gateway = UKPaymentGateway()
        gateway.make_payment(amount=amount, currency="EUR")
