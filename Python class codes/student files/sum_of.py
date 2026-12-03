def sum_of_(n):
    if n==0:
        return n
    return n+sum_of_(n-1)
print(sum_of_(5))

