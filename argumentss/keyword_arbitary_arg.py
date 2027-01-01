def func(**kargs):
    sum=0
    for key,val in kargs.items():
        sum=sum+val
    print(sum)
        
func(a=1)
func(a=1,b=2)
func(a=1,b=2,c=3)
func(a=1,b=2,c=3,d=4)


