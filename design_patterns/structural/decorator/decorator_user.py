# Add extra functionalities without changing the implementation

from abc import ABC, abstractmethod

class User():
    def __init__(self, id: str) -> None:
        self.__id = id
        
    def get_id(self):
        return self.__id
    
        
class UserRepository(ABC):
    @abstractmethod
    def get_user(self, id: str) -> User:
        pass
    
class SqlRepository(UserRepository):
    def get_user(self, id: str):
        return User(id=id)
    
class InMemoryRepository(UserRepository):
    def __init__(self, repo: UserRepository) -> None:
        super().__init__()
        self.__repo = repo
        self.__cache: list[User] = []
    
    def get_user(self, id: str):
        user = next((u for u in self.__cache if u.get_id() == id), None)
        if user is None:
            print("User fetched from the database")
            user = self.__repo.get_user(id=id)
            self.__cache.append(user)
            return user
        print("User fetched from the cache")
        return user