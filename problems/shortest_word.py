s="I love learning python"
b=s.strip()
count=float('inf')
cur_count=0
cur_word=""
shortest_word=""
if b:
    for ch in b:
        if ch!=" ":
            cur_count+=1
            cur_word+=ch
        else:
            if cur_count<count:
                count=cur_count
                shortest_word=cur_word
            cur_count=0
            cur_word=""
    if cur_count<count:
        count=cur_count
        shortest_word=cur_word
print(shortest_word)