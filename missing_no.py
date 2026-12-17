a=[1,2,4,5,6]
sum=(a[-1]*(a[-1]+1))/2
total=0
for i in range(len(a)):
    total+=a[i]
miss=sum-total
print(miss)

