import numpy 
import time
start_time=time.time()
for i in range(500):
    pass
stop_time=time.time()
print("Using for:",stop_time-start_time)

star_time=time.time()
numpy.arange(500)
sto_time=time.time()
print("Using numpy:",sto_time-star_time)


# import numpy 
# import time
# start_time=time.time()
# for i in range(100000000):
#     pass 
# end_time=time.time()
# print("For total time:",end_time-start_time)

# start_time=time.time()
# numpy.arange(100000000)
# end_time=time.time()

# print("numpy total time:",end_time-start_time)