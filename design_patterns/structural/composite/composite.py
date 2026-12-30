from abc import ABC, abstractmethod

class FileBase(ABC):
    @abstractmethod
    def get_size(self) -> float:
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        pass
    
class File(FileBase):
    def __init__(self, name: str, size: float) -> None:
        super().__init__()
        self.__name = name
        self.__size = size
        
    def get_size(self):
        return self.__size
    
    def get_name(self):
        return self.__name
    
    
class Folder():
    
    def __init__(self, name: str) -> None:
        self.__name = name
        self.__files: list[FileBase] = []
        
    def add_file(self, file: FileBase):
        self.__files.append(file)
        
    def remove_file(self, file: FileBase):
        self.__files.remove(file)
        
    def get_size(self):
        total_size = 0
        for file in self.__files:
            total_size += file.get_size()
            
        return total_size
    
    