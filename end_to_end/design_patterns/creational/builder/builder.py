# Centralize the creation of complex objects in one place

from abc import ABC, abstractmethod
from typing import Self
from computer import Computer

class ComputerBuilderBase(ABC):
    @abstractmethod
    def set_cpu(self) -> Self:
        pass

    @abstractmethod
    def set_ram(self) -> Self:
        pass

    @abstractmethod
    def set_storage(self) -> Self:
        pass

    def set_gpu(self) -> Self:
        return self

    @abstractmethod
    def get_computer(self) -> Computer:
        pass

class GamingComputerBuikder(ComputerBuilderBase):
    __computer = Computer()
    def set_cpu(self) -> Self:
        self.__computer.set_cpu(cpu="Gaming CPU")
        return self
    
    def set_ram(self) -> Self:
       self.__computer.set_ram(ram="Gaming RAM")
       return self

    def set_storage(self) -> Self:
        self.__computer.set_storage(storage="Gaming Storage")
        return self

    def set_gpu(self) -> Self:
            self.__computer.set_gpu(gpu="Gaming GPU")
            return self
    
    def get_computer(self) -> Computer:
            return self.__computer


class OfficeComputerBuikder(ComputerBuilderBase):
    __computer = Computer()
    def set_cpu(self) -> Self:
        self.__computer.set_cpu(cpu="Office CPU")
        return self
    
    def set_ram(self) -> Self:
       self.__computer.set_ram(ram="Office RAM")
       return self

    def set_storage(self) -> Self:
        self.__computer.set_storage(storage="Office Storage")
        return self

    def get_computer(self) -> Computer:
            return self.__computer