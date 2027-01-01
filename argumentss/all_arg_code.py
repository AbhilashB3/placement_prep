def ar(a,b,c):
    return a+b+c

print(ar(7,6,9))


def  ka(a,b,c):
    return a*b*c

print(ka(a=12,c=9,b=11))



def ab(a,b,c,d=0,e=1):
    return a,b,c,d,e
    
print(ab(a=1,b=2,c=1,d=1))


def arbg(q,w,*e):
    return q+w+sum(e)
    
print(arbg(1,2,3,4,5,6,7,8,9))




def ardf(**c):
    return sum(c.values())

print(ardf(a=3, b=5, d=7, e=11, f=10, g=181, h=15))