def add(a,b,*c):
    return a+b+sum(c)

print(add(10,20,30,40,50))
print(add(10,20,30,40))
print(add(10,20,30,40,50,60,70))


# def fun(a,b,*c):
#     return a,b,c
#                            # arbitary is used to take any no of inputs and uses tuple to store them
# print(fun(1,2,3,4,5,6,7))





