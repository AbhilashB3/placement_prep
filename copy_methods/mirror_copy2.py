a=[1,2,3]
b=a
print(b is a)
b[1]=9
print(a)
print(b)
#In mirror copy any changes made to primitive datatype copied object affect original object
#In mirror copy any changes made to non primitive datatype copied object won't affect original object