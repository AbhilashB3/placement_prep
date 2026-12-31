a=[1,2,3,4,5]
target=9
is_found=False
for i in range(len(a)):
    if a[i]==target:
        is_found=True
        print(i)
if not is_found:
    print(f"{target} not found")