from abc import ABC,abstractmethod

class A(ABC):
    @abstractmethod
    def show(self):
        print("i am show")