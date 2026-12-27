
# Responsibility is passed from one approver to another
from abc import ABC, abstractmethod

class ExpensesReport:
    def __init__(self, description: str, amount: float) -> None:
        self.__description = description
        self.__amount = amount

    def get_description(self):
        return self.__description

    def get_amount(self):
        return self.__amount


class Approver(ABC):
    __next_approver: "Approver"

    @abstractmethod
    def process_request(self, report: ExpensesReport):
        pass

    def set_next_approver(self, next_approver: "Approver"):
        self.__next_approver = next_approver
        return next_approver

    def get_next_approver(self):
        return self.__next_approver


class Manager(Approver):
    def process_request(self, report: ExpensesReport):
        if report.get_amount() <= 1000:
            print(f"Manager approved {report.get_description()} £{report.get_amount()}")
        else:
            self.get_next_approver().process_request(report=report)

class Director(Approver):
    def process_request(self, report: ExpensesReport):
        if report.get_amount() <= 10000:
            print(f"Director approved {report.get_description()} £{report.get_amount()}")
        else:
            self.get_next_approver().process_request(report=report)
            
class ExecutiveDirector(Approver):
    
    def process_request(self, report: ExpensesReport):
        print(f"Executive director approved {report.get_description()} £{report.get_amount()}")