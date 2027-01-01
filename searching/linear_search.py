a=[1,7,3,9,4,0]
target=11
is_found=False
for i in range(len(a)):
    if a[i]==target:
        is_found=True
        print(i)
if not is_found:
    print(f"{target} not found")





# a=[1,7,3,9,4,0]
# target=11
# for i in range(len(a)):
#     if a[i]==target:
#         print("target found",i)
# if target not in a:
#     print("Target not found")