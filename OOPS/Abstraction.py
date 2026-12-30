from abc import ABC, abstractmethod
class ATM(ABC):

    @abstractmethod
    def withdraw(self):
        print("Hi")

class SBI_ATM(ATM):

    def withdraw(self):
        print("Withdraw money")

s= SBI_ATM()
s.withdraw()