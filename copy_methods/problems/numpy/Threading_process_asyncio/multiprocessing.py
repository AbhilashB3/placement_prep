import threading,time
def restaurant(order,t):
    
    print(f"Your {order} is getting ready...")
    time.sleep(t)
    print(f"Your {order} is ready now...")

w1=threading.Thread(target=restaurant,args=("Chicken",3))
w2=threading.Thread(target=restaurant,args=("Mutton",5))
w3=threading.Thread(target=restaurant,args=("Fish",2))

w1.start()
w2.start()
w3.start()

w1.join()
w2.join()
w3.join()