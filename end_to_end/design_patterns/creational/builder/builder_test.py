from director import Director
from builder import GamingComputerBuikder, OfficeComputerBuikder


def get_gaming_computer():
    director = Director()
    return director.build_compter(builder=GamingComputerBuikder())


def get_office_computer():
    director = Director()
    return director.build_compter(builder=OfficeComputerBuikder())

print("Gaming computer:")
print(get_gaming_computer())

print("------------------------")
print("Office computer:")
print(get_office_computer())