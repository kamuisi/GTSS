# Some allowed libraries
# import threading, multiprocessing, concurrent.futures, asyncio
# import joblib, math, string, re, collections, queue 
# Your code here
import multiprocessing
import time

def worker(In):
    return sum(In)

def MAIN(A):
    # Your code here
    n = len(A)
    
    available_cpus = multiprocessing.cpu_count()
    total_work = available_cpus * 3
    chunk_size = (n + total_work - 1) // total_work
    chunks = [A[i * chunk_size : (i + 1) * chunk_size] for i in range(total_work)]
    
    # start_time = time.perf_counter()
    with multiprocessing.Pool() as pool:
        Out = pool.map(worker, chunks)
    # end_time = time.perf_counter()
    # print(f"Processing Time: {end_time - start_time} seconds")
    return sum(Out)

if __name__ == "__main__":
    A = [1] * 1_000_000
    start_time = time.perf_counter()
    # result = MAIN(A)
    MAIN(A)
    end_time = time.perf_counter()
    print(f"Execution Time: {end_time - start_time} seconds")
    # print(result)  
