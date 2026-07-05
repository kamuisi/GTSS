import multiprocessing
import time

found = None
K_shared = None
A_shared = None

def initworker(f, k, a):
    global found, K_shared, A_shared
    found = f
    K_shared = k
    A_shared = a

def worker(start, end):
    global found, K_shared, A_shared
    check_freq = 1000
    K = K_shared.value
    A = memoryview(A_shared).cast('b').cast('i')
    for i in range(start, end):
        if i % check_freq == 0:
            if found.value != -1:
                return
        if A[i] == K:
            found.value = i
            return


def MAIN(str, k):
    with open(str, 'r') as file:
        A = [int(x) for x in file.read().split()]
    n = len(A)

    num_workers = multiprocessing.cpu_count() * 3
    chunk_size = (n + num_workers - 1) // num_workers
    chunks = [(i,i + chunk_size) for i in range(0, n-1, chunk_size)]

    a = multiprocessing.RawArray('i', A)
    f = multiprocessing.Value('i', -1)
    k_shared = multiprocessing.Value('i', k)

    with multiprocessing.Pool(initializer=initworker, initargs=(f, k_shared, a)) as pool:

        pool.starmap(worker, chunks)
    
    return f.value

if __name__ == '__main__':
    filename = 'input.txt'
    K = 1000000
    start_time = time.perf_counter()
    result = MAIN(filename, K)
    end_time = time.perf_counter()
    print(f"Result: {result}")
    print(f"Time taken: {end_time - start_time} seconds")