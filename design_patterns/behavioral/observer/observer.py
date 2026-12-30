from abc import ABC, abstractmethod


class Observer(ABC):
    @abstractmethod
    def update(self, message: str):
        pass


class PhoneObserver(Observer):
    def update(self, message: str):
        self.__weather = message
    
    def display(self):
        print(f"Phone display wweather: {self.__weather}")


class TVObserver(Observer):
    def update(self, message: str):
         self.__weather = message

    def display(self):
            print(f"TV display wweather: {self.__weather}")

class Subject(ABC):
    @abstractmethod
    def add_observer(self, observer: Observer):
        pass

    @abstractmethod
    def remove_observer(self, observer: Observer):
        pass

    @abstractmethod
    def notify_observers(self):
        pass


class WeatherStation(Subject):
    def __init__(self) -> None:
        self.__observers: list[Observer] = []
        self.__weather = ""

    def add_observer(self, observer: Observer):
        self.__observers.append(observer)

    def remove_observer(self, observer: Observer):
        self.__observers.remove(observer)
        
    def notify_observers(self):
        for observer in self.__observers:
            observer.update(self.__weather)

    def set_weather(self, weather: str):
        self.__weather = weather