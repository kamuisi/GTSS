# Some allowed libraries
# import threading, multiprocessing, concurrent.futures, asyncio
# import joblib, math, string, re, collections, queue 
# Your code here
import multiprocessing
import time

Q_global = None

def init_worker(q_val):
    global Q_global
    Q_global = q_val

def fib_worker(n):
    Q = Q_global
    target_n = n + 1
    a, b = 0, 1
    for bit in bin(target_n)[2:]: 
        c = (a * ((b << 1) - a)) % Q # F(2k) = F(k) * [2F(k+1) – F(k)]
        d = (a * a + b * b) % Q # F(2k + 1) = F(k)^2 + F(k+1)^2
        if bit == '0': 
            a, b = c, d
        else:
            a, b = d, (c + d) % Q

    return a

def MAIN(input_file_path):
    # Your code here
    results = []
    with open(input_file_path, 'r') as file:
        data = file.read().split()

    i = iter(data)

    N = int(next(i))
    Q = int(next(i))
    A = [int(next(i)) for _ in range(N)]

    available_cpus = multiprocessing.cpu_count()
    chunk_size = (N + available_cpus - 1) // available_cpus
    
    with multiprocessing.Pool(processes=available_cpus, initializer=init_worker, initargs=(Q,)) as pool:
        results = list(pool.imap(fib_worker, A, chunksize=chunk_size))
    return results

def MAIN(N, Q, A):
    # Your code here
    results = []

    available_cpus = multiprocessing.cpu_count()
    chunk_size = (N + available_cpus - 1) // available_cpus
    

    with multiprocessing.Pool(processes=available_cpus, initializer=init_worker, initargs=(Q,)) as pool:
        results = list(pool.imap(fib_worker, A, chunksize=chunk_size))


    # for i in range(N):
    #     results.append(parallel_fib(A[i] + 1, Q))
    return results


if __name__ == "__main__":
    N = 1_000_000
    Q = 1000000000
    A = list(range(1, N + 1))
    start_time = time.time()
    result = MAIN(N, Q, A)
    end_time = time.time()
    print(f"Execution Time: {end_time - start_time} seconds")
    # print(result)  