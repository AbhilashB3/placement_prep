def rec(n):
    if n==1:
        return 1
    return n+rec(n-1)
    rec(n-1)

#print(rec(10))
a=rec(10)
print(a)