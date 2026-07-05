from multiprocessing import Pool, RawArray, Process
import random

global shared_A
global shared_flags
global shared_scan
def init_worker(args):
    global shared_A, shared_flags, shared_scan
    temp_A, temp_flags, temp_scan = args
    shared_A = memoryview(temp_A).cast('b').cast('i')
    shared_flags = memoryview(temp_flags).cast('b').cast('i')
    shared_scan = memoryview(temp_scan).cast('b').cast('i')


def filter(args):
    index, pivot = args
    if shared_A[index] < pivot:
        return 1
    return 0

def B_Calc(In, i):
    B = In[2*i] + In[2*i + 1]
    return B  

def Out_Calc(In, C, i):
    if i % 2 == 0:
        return C[(i - 1) // 2] + In[i]
    else:
        return C[i // 2]

def PrefixSum(pool, In, n, Out):
    C = [0] * (n // 2)
    if n == 1:
        Out[0] = In[0]
        return

    B_args = [(In, i) for i in range(n // 2)]

    B = pool.starmap(B_Calc, B_args)

    PrefixSum(pool, B, n // 2, C)

    C_args = [(In, C, i) for i in range(1, n)]

    Out[0] = In[0]
    results = pool.starmap(Out_Calc, C_args)

    for i, val in enumerate(results, start=1):
        Out[i] = val

    

def packing(args):
    start, A_i, i, offset = args
    # print(A_i, i, shared_scan[i])
    if shared_flags[i] == 1:
        shared_A[start + shared_scan[i] - 1] = A_i
    else :
        shared_A[i + 1 - shared_scan[i] + offset - 1] = A_i

def filter_packing(start, end, pivot, args):
    size = end - start
    pool = Pool(processes=2, initializer=init_worker, initargs=(args,))
    temp_flags = pool.map(filter, [(i, pivot) for i in range(start, end)])
    temp_scan = [0] * size
    PrefixSum(pool, temp_flags, size, temp_scan)

    for i, val in enumerate(temp_flags):
        shared_flags[i + start] = val

    for i, val in enumerate(temp_scan):
        shared_scan[i + start] = val

    pool.map(packing, [(start, shared_A[i], i, temp_scan[-1]) for i in range(start, end)])
    pool.close()
    pool.join()
    return temp_scan[-1]


def Quick_Sort(start, end, args):
    size = end - start
    init_worker(args)
    if size <= 250: # avoid bomd process overhead
        for i, var in enumerate(sorted(shared_A[start:end])):
            shared_A[i + start] = var
            
        return
    pivot = shared_A[random.randint(start, end - 1)]
    mid = filter_packing(start, end, pivot, args) + start
    
    p1 = Process(target=Quick_Sort, args=(start, mid, args))
    p2 = Process(target=Quick_Sort, args=(mid, end, args))
    
    p1.start()
    p2.start()
    p1.join()
    p2.join()



if __name__ == '__main__':
    A = random.sample(range(1, 10001), 2000)
    a = RawArray('i', A)
    flags = RawArray('i', len(A))
    scan = RawArray('i', len(A))
    args = (a, flags, scan)
    Quick_Sort(0, len(A), args)
    print(a[:])
    