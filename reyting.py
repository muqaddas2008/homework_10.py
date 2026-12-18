ismlar = []
ballar = []

n = int(input("Talabalar sonini kiriting: "))

for i in range(n):
    ismlar.append(input(f"(i+1)-ism: "))
    ballar.append(int(input("Ball: ")))


for i in range(n):
    print(f"{ismlar[i]} : {ballar[i]}")

ortacha = sum(ballar) / n
eng = max(ballar)    
ism = ismlar[ballar.index(eng)]

print(f"Ortacha: {ortacha:.1f}")
print(f"eng yaxshi: {ism} ({eng})")

print("Ortachadan yuqori: ")

for i in range(n):
    if ballar[i] > ortacha:
        print(" ", ismlar[i])

