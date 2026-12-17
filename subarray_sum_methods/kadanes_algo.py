nums=[-2, 1, -3, 4, -1, 2, 1, -5, 12]
sum=0
final_sum=0
for num in nums:
    cur_sum=sum+num
    if cur_sum>0:
        sum=cur_sum
        if sum>final_sum:
            final_sum=sum
    else:
        sum=0
print(final_sum)

