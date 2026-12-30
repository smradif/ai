# Handle one big operation in one place

class InventoryService():
    def check_stoke(self, product_id: str) -> bool:
        print(f"Stock available for product: {product_id}")
        return True
    
class PaymentService():
    def process_payment(self, user_id: str, amount: float):
        print(f"Payment processed for user: {user_id} and amount: {amount}")
        return True
    
class NotificationService():
    def send_receipt(self, user_id: str):
        print(f"Receipt send to user: {user_id}")
        
        
        
class OrderFacade():
    def __init__(self) -> None:
        self.__inventory = InventoryService()
        self.__payment = PaymentService()
        self.__notification = NotificationService()
        
    def place_order(self, user_id: str, product_id: str, amount: float) -> bool:
        if self.__inventory.check_stoke(product_id=product_id) is not True:
            return False
        if self.__payment.process_payment(user_id=user_id, amount=amount) is not True:
            return False
        self.__notification.send_receipt(user_id=user_id)
        return True
        