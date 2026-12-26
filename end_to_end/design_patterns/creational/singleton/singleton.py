# Create one instance of the class

from threading import Lock


class SingletonMetalass(type):
    _instance: dict[object, object] = {}
    _lock: Lock = Lock()

    def __call__(self, *args: object, **kwds: object):
        with self._lock:
            if self not in self._instance:
                instance = super().__call__(*args, **kwds)
                self._instance[self] = instance
        return self._instance[self]


class Singleton(metaclass=SingletonMetalass):
    value: str = ""

    def __init__(self, value: str):
        self.value = value
