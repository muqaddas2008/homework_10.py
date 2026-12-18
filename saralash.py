sonlar = [5, 2, 8, 1, 3]

n = len(sonlar)

for i in range(n):
    for j in range(n - 1):
        if sonlar[j] > sonlar[j + 1]:
            sonlar[j], sonlar[j + 1] = sonlar[j + 1], sonlar[j]

print(sonlar) 