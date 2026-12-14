import threading
import time

def prepare_tea():
    print("preparing tea")
    time.sleep(3)
    print("Tea is ready")

def prepare_breakfast():
    print("prepare breakfast")
    time.sleep(3)
    print("Breakfast is ready")

t1=threading.Thread(target=prepare_tea)    
t2=threading.Thread(target=prepare_breakfast)

t1.start()
t2.start()

print("All actions performed")