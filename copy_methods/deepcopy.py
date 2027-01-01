 #In deepcopy when inner object is changed it won't affect original copy and has different inner and outer memory reference
import copy
a=[1,2,3,[4]]
b=copy.deepcopy(a)
print(a)
print(b)
print(a is b)
print(a[3] is b[3])
b[3][0]=10
print(a)
print(b)
print(b[3] is a[3])