a=[1,2,3,4,5,6,7,8]
target=11
l=0
r=len(a)-1
is_search=True
while(l<=r):
    mid=(l+r)//2
    if a[mid]==target:
        is_search=False
        print("Target Found",mid)
        break
    elif a[mid]<target:
        l=mid+1
    elif a[mid]>target:
        r=mid-1
if is_search:
    print("Not found")