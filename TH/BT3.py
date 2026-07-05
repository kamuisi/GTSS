# Some allowed libraries
# import threading, multiprocessing, concurrent.futures, asyncio
# import joblib, math, string, re, collections, queue 
# Your code here
import multiprocessing
import time

B_T = None

def initworker(B_T_val):
    global B_T
    B_T = B_T_val

def mul_worker(A):
    B = B_T     
    return [sum(x * y for x, y in zip(A, B_col)) for B_col in B]

def MAIN(A, B):
    # Your code here
    # B_T = list(zip(*B))
    n = len(A)
    available_cpus = multiprocessing.cpu_count()
    chunk_size = (n + available_cpus - 1) // available_cpus


    with multiprocessing.Pool(processes=available_cpus, initializer=initworker, initargs=(list(zip(*B)),)) as pool:
        C = list(pool.imap(mul_worker, A, chunksize=chunk_size))

    return C
if __name__ == "__main__":
    n = 5000
    A = [[1 for _ in range(n)] for _ in range(n)]
    B = [[1 for _ in range(n)] for _ in range(n)]
    start_time = time.time()
    C = MAIN(A, B)
    end_time = time.time()
    # print(C)
    print(f"Time taken: {end_time - start_time} seconds")