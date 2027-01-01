a=[-10,-10,5,2,3,9,-11]
prod=float("-inf")
for i in range(len(a)):
    for j in range(i+1,len(a)):
        for k in range(j+1,len(a)):
            if a[i]*a[j]*a[k]>prod:
                prod=a[i]*a[j]*a[k]
                print(a[i],a[j],a[k])
print(prod)