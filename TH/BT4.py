# Some allowed libraries
# import threading, multiprocessing, concurrent.futures, asyncio
# import joblib, math, string, re, collections, queue 
# Your code here
import multiprocessing
import time
import random
    
C_Shared = None
Array_Shared = None

def binary_search(A, target, is_A, start, end):
    l, r = start, end - 1
    while l <= r:
        mid = (l + r) // 2
        if A[mid] < target:
            r = mid - 1
        elif A[mid] > target:
            l = mid + 1
        else:
            if is_A:
                r = mid - 1
            else:
                l = mid + 1
    return l

def initworker(c, array):
    global C_Shared, Array_Shared
    C_Shared = memoryview(c).cast('b').cast('i')
    Array_Shared = array

def worker(args):
    start_x, end_x, offset_x, start_y, end_y, is_A = args
    X = memoryview(Array_Shared).cast('b').cast('i')[start_x:end_x]
    Y = memoryview(Array_Shared).cast('b').cast('i')[start_y:end_y]
    for i in range(len(X)):
        x = X[i]
        m1 = binary_search(Y, x, is_A, 0, len(Y))
        C_Shared[start_x + i + m1 - offset_x] = x

def merge(pool, A, n1, B, n2):
    Array_Shared[:n1] = A
    Array_Shared[n1:n1 + n2] = B
    chunk = (n1 + n2) // (multiprocessing.cpu_count() * 4) + 1
    n3 = n1 + n2
    args = [(i, min(i + chunk, n1), 0, n1, n3, True) for i in range(0, n1, chunk)] + [(n1 + j, min(n1 + j + chunk, n3), n1, 0, n1, False) for j in range(0, n2, chunk)]
    pool.map(worker, args)
    return list(C_Shared[:n3])
    

def radix_sort(arr):
    max_val = max(arr)
    
    shift = 0
    while (max_val >> shift) > 0:
        buckets = [[] for _ in range(256)]
        for num in arr:
            byte = (num >> shift) & 0xFF
            buckets[byte].append(num)
        
        arr = []
        for bucket in reversed(buckets):
            arr.extend(bucket)
            
        shift += 8
    return arr

def merge_sort(pool, A):   
    # start_time = time.perf_counter()
    n = len(A)
    chunk =  n // 4
    sorted_subarrays = pool.map(radix_sort, [A[0:chunk], A[chunk:2*chunk], A[2*chunk:3*chunk], A[3*chunk:n]])

    left = merge(pool, list(sorted_subarrays[0]), chunk, list(sorted_subarrays[1]), chunk)
    
    right = merge(pool, list(sorted_subarrays[2]), chunk, list(sorted_subarrays[3]), len(sorted_subarrays[3]))
    
    merge(pool, left, len(left), right, len(right))

    # end_time = time.perf_counter()
    # print(f"Merging {len(A)} elements took {end_time - start_time:.2f} seconds")
    return list(C_Shared[:])


def MAIN(A):   
    n = len(A)
    C = multiprocessing.RawArray('i', n)
    Buffer_Array = multiprocessing.RawArray('i', n)
    initworker(C, Buffer_Array)
    with multiprocessing.Pool(initializer=initworker, initargs=(C, Buffer_Array)) as pool:
        B = merge_sort(pool, A)
    return B

if __name__ == "__main__":
    A = [random.randint(0, 1000) for _ in range(1000000)]
    # A = [5, 1, 7, 2, 1, 6, 3, 8, 4]
    start_time = time.perf_counter()
    result = MAIN(A)
    end_time = time.perf_counter()
    print(f"Execution time: {end_time - start_time:.2} seconds")
    print(result)
