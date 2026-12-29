string="python programming is fun"
b=string.strip()
count=0
cur_count=0
cur_word=""
longest_word=""
if b:
    for words in b:
        for ch in words:
            if ch!=" ":
                cur_count+=1
                cur_word+=ch
            else:
                if cur_count>count:
                    count=cur_count
                    longest_word=cur_word
                cur_count=0
                cur_word=""
        if cur_count>count:
            count=cur_count
            longest_word=cur_word
    print(longest_word)