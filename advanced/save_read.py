import pickle
from pathlib import Path

FILE_NAME = "person.pkl"
dir = Path(__file__).resolve().parent
full_path = f"{dir}/{FILE_NAME}"

class Person:
    def __init__(self, id: int, name: str, age: int):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name
    def get_age(self):
        return self.__age


def save_person(person: Person):
    with open(full_path, "wb") as file:
        pickle.dump(person, file)

def get_person():
    with open(full_path, "rb") as file:
        person = pickle.load(file)
        return person
    pass

if __name__ == "__main__":
    save_person(person=Person(1, 'Bob', 25))

    person = get_person()
    print(f"Person: {person.get_name()}")