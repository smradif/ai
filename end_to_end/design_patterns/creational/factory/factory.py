# Handles the creation of objects

from __future__ import annotations
from abc import ABC, abstractmethod

class Company(ABC):
    @property
    @abstractmethod
    def get_short_name(self) -> str:
        pass
    
    
    @abstractmethod
    def print_name(self) -> str:
        pass

class Microsoft(Company):
    @property
    def get_short_name(self):
        return "Microsoft"
    
    def print_name(self):
        return "MSFT"

class Apple(Company):
    @property
    def get_short_name(self):
        return "APPL"
    
    def print_name(self):
        return "Apple"
    


class CompanyFactory():
    companies: dict[str, type[Company]] = {}

    def __init__(self) -> None:
        self.companies["MSFT"] = Microsoft
        self.companies["APPL"] = Apple

    def get_company(self, short_name: str):
        company = self.companies.get(short_name)
        if company is not None:
           return company()
        raise ValueError(f"Unable to find company {short_name}")

        
