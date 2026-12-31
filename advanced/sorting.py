from operator import attrgetter

class Address:
    def __init__(self, city: str, country: str):
        self.city = city
        self.country = country

class Company:
    def __init__(self, name: str, city: str):
        self.name = name
        self.city = city

class Person:
    def __init__(self, name: str, age: int, address: Address, company: Company):
        self.name = name
        self.age = age
        self.address = address
        self.company = company


people = [
    Person("John", 25, Address("London", "UK"), Company("Microsoft", "US")),
    Person("Dan", 30, Address("Paris", "France"), Company("Apple", "UK")),
    Person("Bob", 35, Address("Bonn", "Germany"), Company("Siemens", "Germany"))
    ]


def sort_by(keys: list[str], reverse: bool = False):
    sorting_key = ""
    keys_length = len(keys) - 1
    for i, key in enumerate(keys):
        if i == keys_length:
            sorting_key += key
        else:
            sorting_key += f"{key}."
    sorted_people = sorted(people, key=attrgetter(sorting_key), reverse=reverse)
    print([p.address.city for p in sorted_people])


print("Sort by address city ascending")
sort_by(keys=["address", "city"])
print("------------------------------")
print("Sort by address city descending")
sort_by(keys=["address", "city"], reverse=True)

print("Sort by company name ascending")
sort_by(keys=["company", "name"])
print("------------------------------")
print("Sort by company name descending")
sort_by(keys=["company", "name"], reverse=True)