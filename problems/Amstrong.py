a=int(input())
temp=a
pow=len(str(a))
res=0
for ch in range(len(str(a))):
    final_val=a%10
    res+=final_val**pow
    a=a//10
if res==temp:
    print("Amstrong")
else:
    print("Not Amstrong")