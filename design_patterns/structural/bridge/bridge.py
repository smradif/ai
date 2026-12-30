# Seperate abstraction from implementation to avoid tight coupling

from abc import ABC, abstractmethod

class MessageSenderBase(ABC):
    @abstractmethod
    def send_message(self, subject: str, body: str):
        pass
    
    
class EmailSender(MessageSenderBase):
    def send_message(self, subject: str, body: str):
        print(f"Email Message subject: {subject} - body: {body}")
        
class SMSSender(MessageSenderBase):
    def send_message(self, subject: str, body: str):
        print(f"SMS Message subject: {subject} - body: {body}")
        
        
