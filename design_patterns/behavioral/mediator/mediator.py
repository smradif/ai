from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, mediator: "ChatMediator", name: str) -> None:
        self.__mediator = mediator
        self.__name = name

    def get_mediator(self):
        return self.__mediator

    def get_name(self):
        return self.__name

    @abstractmethod
    def send(self, message: str):
        pass

    @abstractmethod
    def receive(self, message: str, sender_name: str):
        pass


class ChatUser(User):
    def __init__(self, mediator: "ChatMediator", name: str) -> None:
        super().__init__(mediator, name)

    def send(self, message: str):
        self.get_mediator().send_message(message=message, sender=self)

    def receive(self, message: str, sender_name: str):
        print(f"{self.get_name()} received from {sender_name}: {message}")


class ChatMediator(ABC):
    @abstractmethod
    def register_user(self, user: User):
        pass

    @abstractmethod
    def send_message(self, message: str, sender: User):
        pass


class ChatRoom(ChatMediator):
    __users: list[User] = []

    def register_user(self, user: User):
        self.__users.append(user)

    def send_message(self, message: str, sender: User):
        for user in self.__users:
            if user is not sender:
                user.receive(message=message, sender_name=sender.get_name())
