n = int(input("Nechta son kiritasiz: "))

juft = []

for i in range(n):
    son = int(input("Sonni kiriting: "))

    if son % 2 == 0:
        juft.append(n)

print("Juftlar:", juft)
print("Soni:", len(juft))
print("Ortacha:", sum(juft) / len(juft))

