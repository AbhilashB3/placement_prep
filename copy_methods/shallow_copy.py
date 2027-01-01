import copy
a=[1,2,3,[4]]
b=copy.copy(a)
print(a)
print(b)
print(a is b)
print(a[3] is b[3])
b[3][0]=10
print(a)
print(b)
print(b[3] is a[3])



#In shallow copy the original object and copy object have same memory reference for nested(inner) objects but 
#for outer object memory reference is different and any change made to copied object may effect original copy
