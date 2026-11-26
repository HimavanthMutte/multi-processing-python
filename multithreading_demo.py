import threading
import time 

def expensive_operation(list):
    for i in range(10**8):
        boolean = i in list

NUM_THREADS = 10

current_threads = []

starting_time = time.time() 

ele_list = [1,2,3]

for i in range(NUM_THREADS):
    thread = threading.Thread(name=f"Thread-{i}",daemon=False,target=expensive_operation,args=(list,))
    current_threads.append(thread)
    thread.start()

for i in range(NUM_THREADS):
    current_threads[i].join()

print("Total Time Taken -",round(time.time() - starting_time,2))




