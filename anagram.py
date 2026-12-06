a="listen"
b="tenlis"
s1={}
s2={}
for ch in a:
    if ch in s1:
        s1[ch]+=1
    else:
        s1[ch]=1
    if ch in s2:
        s2[ch]+=1
    else:
        s2[ch]=1
for ch in a:
    if ch in s1:
        s2[ch]-=1
for key,val in s2.items():
    if key==0:
        print("palindrome")
    else:
        print("Not Polindrome")

print(s1)
print(s2)
        