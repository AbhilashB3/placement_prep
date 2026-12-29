s="Hello world"
b=s.strip()
count=0
cur_count=0
if b:
    for ch in range(len(b)):
        if b[ch]!=" ":
            cur_count+=1

        else:
            if cur_count>count:
                count=cur_count
            cur_count=0
    if cur_count>count:
        count=cur_count
    print(count)