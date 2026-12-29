s="This is python programming"
count=0
is_len=True
for ch in s:
    if ch==" ":
        is_len=False
        count+=1
if is_len:
    pass
else:
    count+=1
print(count)


# s="This is python programming"
# b=s.strip()
# count=0
#if b:
#   for ch in b:
#       if ch==" ":
#           count+=1
#   count+=1
# print(count)