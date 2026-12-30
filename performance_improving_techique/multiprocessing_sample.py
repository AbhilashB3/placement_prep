import multiprocessing,time
def restaurant(order,t):
    
    print(f"Your {order} is getting ready...")
    time.sleep(t)
    print(f"Your {order} is ready now...")
if __name__ == "__main__":
    p1=multiprocessing.Process(target=restaurant,args=("Chicken",3))
    p2=multiprocessing.Process(target=restaurant,args=("Mutton",5))
    p3=multiprocessing.Process(target=restaurant,args=("Fish",2))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()