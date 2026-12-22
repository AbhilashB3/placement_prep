import copy
a=[[1,2],[3,4]]
b=copy.copy(a)
# print(id(a))        #In shallow copy the original object and copy object have same memory reference for nested(inner) objects but 
# print(id(b))        #for outer object memory reference is different and any change made to copied object may effect original copy
print(a is b)
# print(id(b[0]))
# print(id(a[0]))
print(b[0] is a[0])
b[0][0]=10
print(b)
print(a)