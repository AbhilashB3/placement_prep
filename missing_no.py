# a=[1,2,4,5,6]
# sum=(a[-1]*(a[-1]+1))/2
# total=0
# for i in range(len(a)):
#     total+=a[i]
# miss=sum-total
# print(miss)

a=[1,2]
b=a
c=[1,2,3]
print(id(a))
print(id(b))
print(id(c))
print(b is a)
print(b)


d=10
e=10
print(id(d))
print(id(e))
print(d is e)