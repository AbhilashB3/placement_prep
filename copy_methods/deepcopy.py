import copy
a=[[1,2],[3,4]]
b=copy.deepcopy(a)
# print(b is a)
print(b[0] is a[0])      #In deepcopy when inner object is changed it won't affect original copy and has different inner and outer memory reference
# b[0][0]=10
# print(a)
# print(b)