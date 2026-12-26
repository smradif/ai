from abc import ABC, abstractmethod
from bridge import MessageSenderBase

class Notification(ABC):
    @abstractmethod
    def notify(self, message: str):
        pass
    
class RegularNotification(Notification):
    __sender: MessageSenderBase
    
    def __init__(self, sender: MessageSenderBase) -> None:
        super().__init__()
        self.__sender = sender
        
    def notify(self, message: str):
        self.__sender.send_message(subject="Update", body=message)
        
class UrgentNotification(Notification):
    __sender: MessageSenderBase
    
    def __init__(self, sender: MessageSenderBase) -> None:
        super().__init__()
        self.__sender = sender
        
    def notify(self, message: str):
        self.__sender.send_message(subject="Urgent Alert", body=message)