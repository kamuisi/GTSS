import time

def fib(n, Q):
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


def MAIN(N, Q, A):
    B = [0] * N
    for i in range(N):
        B[i] = fib(A[i], Q)

    return B


if __name__ == "__main__":
    N = 1_000_000
    Q = 1000000000
    A = list(range(1, N + 1))
    start_time = time.time()
    result = MAIN(N, Q, A)
    end_time = time.time()
    print(f"Execution Time: {end_time - start_time} seconds")
    # print(result)  