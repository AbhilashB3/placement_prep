def num():
    yield "1"
    yield "2"
    yield "3"
    yield "4"
    yield "5"
    yield "6"
a=num()
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))