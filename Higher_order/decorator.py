def greet(fn):
    def wrapper(name):
        print(f"HI {name}")
        fn()
    return wrapper
    

@greet
def greetings():
    print("HELLO")

greetings("bhanu")
