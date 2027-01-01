a=[3,1,9,5,8]
for i in range(len(a)):
    mini=i
    for j in range(i+1,len(a)):
        if a[j]<a[mini]:
            mini=j
    a[i],a[mini]=a[mini],a[i]
print(a)