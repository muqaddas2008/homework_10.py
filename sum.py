def sum_rek(n):
    if n == 1:
        return 1

    return n + sum_rek(n-1)

print(sum_rek(100))
    