from threading import Thread

from singleton import Singleton

def singleton_test(value: str):
    singleton = Singleton(value)
    print(f"Singleton value: {singleton.value}")

if __name__ == "__main__":
    for i in range(1000):
      Thread(target=singleton_test, args=(f"CAR_{i}",)).start()