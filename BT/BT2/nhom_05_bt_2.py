import multiprocessing
import time
import sys

sys.set_int_max_str_digits(1000000)

def divide_and_conquer_fib(n):
# k = n >> 1
    if n == 0:
        return (0, 1)

    a, b = divide_and_conquer_fib(n >> 1)
    c = a * (2*b - a)  # F(2k) = F(k + 1)F(k) + F(k)F(k - 1) = F(k) * [2*F(k+1) – F(k)]
    d = a * a + b * b # F(2k + 1) = F(k + 1)^2 + F(k)^2

    if n & 1: # k la so le
        return (d, c + d) # F(2k + 1), F(2k + 2)
    # k la so chan
    return (c, d) # F(2k), F(2k + 1)

def parallel_fib(target_n):
    n = target_n // 2
    k = target_n - n

    # print(f"Calculating F({n}) and F({k}) in parallel...")

    with multiprocessing.Pool(processes=2) as pool:
        
        result_n = pool.apply_async(divide_and_conquer_fib, (n,))
        result_k = pool.apply_async(divide_and_conquer_fib, (k,))

        fn, fn_plus_1  = result_n.get()
        fk, fk_plus_1 = result_k.get()

        fk_minus_1 = fk_plus_1 - fk

    result = fn_plus_1 * fk + fn * fk_minus_1
    return result

if __name__ == "__main__":
    target_n = 1000

    # start_time = time.time()

    fib_n = parallel_fib(target_n)

    # end_time = time.time()
    print(fib_n)
    # print(f"F({target_n}) = {fib_n}")
    # print(f"Time taken to compute F({target_n}): {end_time - start_time:.4f} seconds")
