def fun(a,b,*c):
    return a,b,c
                           # arbitary is used to take any no of inputs and uses tuple to store them
print(fun(1,2,3,4,5,6,7))


# import math 
# def fun(a,b,*c):
#     return a*b*(math.prod(c))  
# print(fun(1,2,3,4,5,6,7))