a=[1,2,3,4,5,6,7]
k=2
b=[]
for i in range(0,len(a),k):
    temp=[]
    e=min(i+k-1,len(a)-1)
    for j in range(e,i-1,-1):
        temp.append(a[j])
    # print(temp)
    b.append(temp)
print(b)