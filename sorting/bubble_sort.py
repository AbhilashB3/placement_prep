a=[5,3,0,2,7,9,4,1]
is_sort=True
while(is_sort):
    is_sort=False
    for i in range(len(a)-1):
        if a[i]>a[i+1]:
            is_sort=True
            a[i],a[i+1]=a[i+1],a[i]
print(a)
    