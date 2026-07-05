import time
def MAIN(str, k):
    with open(str, 'r') as file:
        A = [int(x) for x in file.read().split()]
    n = len(A)

    for i in range(n):
        if A[i] == k:
            return i
    return -1



if __name__ == '__main__':
    filename = 'input.txt'
    K = 1000000
    start_time = time.perf_counter()
    result = MAIN(filename, K)
    end_time = time.perf_counter()
    print(f"Result: {result}")
    print(f"Time taken: {end_time - start_time} seconds")