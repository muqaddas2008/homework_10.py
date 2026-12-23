with open("sonlar.txt", encoding="utf-8") as sonlar:
    qatorlar = sonlar.readlines()
    
sonlar = []

for i in qatorlar:
    sonlar.append(int(i.strip()))

yigindi = sum(sonlar)
eng_katta = max(sonlar)
ortacha = yigindi / len(sonlar)

print("Yigindi: ", yigindi)
print("Eng katta son: ", eng_katta)
print("Ortachasi: ", ortacha)