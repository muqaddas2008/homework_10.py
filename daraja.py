def daraja(a, n):
    if n == 0:
        return 1

    return a * daraja(a, n-1)

print(daraja(2, 10))