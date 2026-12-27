s1="silent"
s2="listen"
d1={}
if len(s1)!=len(s2):
    print("Not Anagram")
else:
    for i in s1:
        if i in d1:
            d1[i]+=1
        else:
            d1[i]=1
    for j in s2:
        if j in d1:
            d1[j]-=1
        else:
            d1[j]=1
    if all(val==0 for val in d1.values()):
        print("Anagram")
    else:
        print("Not Anagram")