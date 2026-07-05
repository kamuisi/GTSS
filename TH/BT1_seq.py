import time

def MAIN(A):
    return sum(A)


if __name__ == "__main__":
    A = [1] * 1_000_000
    start_time = time.perf_counter()
    # result = MAIN(A)
    MAIN(A)
    end_time = time.perf_counter()
    print(f"Execution Time: {end_time - start_time} seconds")
    # print(result)  