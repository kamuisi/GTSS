from multiprocessing import Pool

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
    Out[1:] = pool.starmap(Out_Calc, C_args)


if __name__ == '__main__':
    In_array = list(range(1, 1001))  
    Out_array = [0]*len(In_array)
    with Pool() as pool:
        PrefixSum(pool, In_array, len(In_array), Out_array)
    print(Out_array)