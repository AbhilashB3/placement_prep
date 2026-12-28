class Bank:
    def __init__(self,balance):
        self.__balance=balance

    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print("Amount Deposited")
    def get_balance(self):
        return self.__balance               
b=Bank(100)
b.deposit(100)
print(b.get_balance())
b.balance=500
print(b.get_balance())