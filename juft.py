n = int(input("Nechta son: "))

juft = []

for i in range (n):
    son = int(input(f"{i+1} - sonni kiriting: " ))

    if son % 2 == 0:
        juft.append(son)

print("Juft sonlar: ", juft)
print("Juft sonlar soni: ", len(juft))

if len(juft) > 0:
    ortacha = sum(juft) / len(juft)
    print("Ortacha: ", ortacha)
else:
    print("Juft son yoq!")



