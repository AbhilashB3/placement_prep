def arthmetic(fun):
    def wrapper():
        print("Starting Calculation")
        fun()
    return wrapper

@arthmetic
def add():
    print(20+10)

@arthmetic
def sub():
    print(20-10)

@arthmetic
def mul():
    print(20*10)

add() 
sub()   
mul()
