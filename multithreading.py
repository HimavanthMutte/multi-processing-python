import threading
import time 

def expensive_operation(list):
    for i in range(10**8):
        boolean = i in list

NUM_THREADS = 3 

current_threads = []

starting_time = time.time() 

list = [1,2,3]

for i in range(NUM_THREADS):
    thread = threading.Thread(name=f"Thread-{i}",daemon=False,target=expensive_operation,args=(list,))
    current_threads.append(thread)
    thread.start()

for i in range(NUM_THREADS):
    current_threads[i].join()

print("Total Time Taken -",time.time() - round(starting_time,2))




