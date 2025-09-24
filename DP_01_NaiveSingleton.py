import time
from threading import Thread

class Singleton(type):
    _instance = {}

    def __call__(self, *args, **kwds):
        if self not in self._instance:
            instance = super().__call__(*args, **kwds)
            time.sleep(1)
            self._instance[self] = instance
        return self._instance[self]
    

class NetworkDriver(metaclass=Singleton):
 
    def log(self):
        print(f"{self}\n")


def create_singleton():
    singleton = NetworkDriver()
    singleton.log()
    return singleton

if __name__ == "__main__":
    # Single threaded
    # s1 = create_singleton()
    # s2 = create_singleton()

    # Multi threaded
    p1 = Thread(target=create_singleton())
    p2 = Thread(target=create_singleton())
    p1.start()
    p2.start()
    



    