import time

def MAIN(A, B):
    n = len(A)
    C = [[1 for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            sum = 0
            for k in range(n):
                sum += A[i][k] * B[k][j]
            C[i][j] = sum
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