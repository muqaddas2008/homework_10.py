with open("matn.txt", encoding="utf-8") as matni:
    qatorlar = matni.readlines()

qatorlar_soni = len(qatorlar)

sozlar = 0
belgilar = 0

for i in qatorlar:
    sozlar += len(i.split())
    belgilar += len(i)    


print("Qatorlar: ", qatorlar_soni)
print("Sozlar: ", sozlar)
print("Belgilar: ", belgilar)