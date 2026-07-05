import time
import random
    

def merge(left, nl, right, nr):
    p1 = 0
    p2 = 0
    p3 = 0
    C = [0] * (nl + nr)
    while p1 < nl and p2 < nr:
        if left[p1] >= right[p2]:
            C[p3] = left[p1]
            p1 += 1
        else:
            C[p3] = right[p2]
            p2 += 1
        p3 += 1
    while p1 < nl:
        C[p3] = left[p1]
        p1 += 1
        p3 += 1
    while p2 < nr:
        C[p3] = right[p2]
        p2 += 1
        p3 += 1


    return C 

def merge_sort(A):
    if len(A) <= 1:
        return A
    mid = len(A) // 2
    left = merge_sort(A[:mid])
    right = merge_sort(A[mid:])
    return merge(left, len(left), right, len(right))

def MAIN(A):   
    return merge_sort(A)

if __name__ == "__main__":
    A = [random.randint(0, 1000) for _ in range(1000000)]
    # A = [5, 1, 7, 2, 1, 6, 3, 8, 4]
    start_time = time.perf_counter()
    result = MAIN(A)
    end_time = time.perf_counter()
    print(f"Execution time: {end_time - start_time:.2} seconds")
    # print(result)
