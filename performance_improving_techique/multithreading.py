import time,threading
def order(item_name,t):
    print(f"Your {item_name} is getting ready...")
    time.sleep(t)
    print(f"Your {item_name} is ready now...") 

w1=threading.Thread(target=order,args=("chicken Biryani",5))
w2=threading.Thread(target=order,args=("Mutton Biryani",10))
w3=threading.Thread(target=order,args=("prawns Biryani",15))

w1.start()
w2.start()
w3.start()

w1.join()
w2.join()
w3.join()
