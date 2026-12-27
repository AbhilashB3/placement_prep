from functools import reduce
a=reduce(lambda prev,cur:prev+cur,[1,2,3,4,54,66,76])
print(a)

# b=reduce(lambda prev,cur:prev*cur,[1,2,3,4,54,66,76])
# print(b)

# c=(reduce(lambda prev,cur:prev+cur,[1,2,3,4,54,66,76],3))
# print(c)