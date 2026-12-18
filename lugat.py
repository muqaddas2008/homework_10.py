# lugat = {"book": "kitob", "pen": "ruchka", "laptop": "noutbook", "pencil": "qalam", "ruler": "chizgich"}

# soz = input("Sozni kiriting: ")
# soz = soz.lower()

# if soz in lugat:
#     print("Ozbekchasi: ", lugat[soz])
# else:
#     print("Bunday soz lugatda yoq!")    





# d = {"ism": "Muqaddas", "yosh": "18", "shahar": "Toshkent"}

# print(f"Ismim: {d['ism']}")
# print(f"Yoshim: {d['yosh']}")
# print(f"Shahrim: {d['shahar']}")

# menyu = {"manti": 8000, "xonim": 10000, "somsa": 12000, "osh": 35000}
# taom = input("Taom: ")
# taom = taom.lower()
# soni = int(input("Nechta zakaz qilasiz? "))

# if taom in menyu:
#     jami = menyu[taom] * soni
#     print(f"Taom: {taom}")
#     print(f"Soni: {soni}")
#     print(f"Jami: {jami} so'm")
# else:
#     print(f"{taom} menyuda yoq!")    




# ombor = {"daftar": 50, "ruchka": 30, "qalam": 10}

# mahsulot = input("Mahsulotni kirgizing: ")
# mahsulot = mahsulot.lower()
# soni = int(input("Sotilgan sonini kiriting: "))

# if mahsulot in ombor:
#     if soni <= ombor[mahsulot]:
#         ombor[mahsulot] -= soni
#         print("Qolgan mahsulot soni: ", ombor[mahsulot])
#     else:
#         print("Qoldiq yetarli emas!")  
# else:
#     print("Mahsulot omborda yoq!")     




# product = {"olma":[10,15000], "nok":[25,30000]}

# while True:
#     choose = int(input("1. Qoshish\n2. Sotish\n3. Narxini ozgartirish\n4. Skladni ko'rish\n5. End\n")) 

#     if choose == 1:
#         nomi = input("Nima qoshasiz: ")
#         soni = int(input("Qancha qoshasiz: "))
#         narx = int(input("Narxni kiriting: "))

#         product[nomi] = [soni,narx]
#         print(f"{nomi} mahsulotdan {soni} ta qushildi !")

#     elif choose == 2:
#         nomi = input("Nima olasiz: ")

#         if nomi in product:
#             soni = int(input("Qancha olasiz: "))
#             if product[nomi][0] >= soni:
#                 product[nomi][0] = product[nomi][0] - soni   
#                 print(f"{nomi} mahsulotdan {soni}-ta oldingiz!")
#             else:
#                 print(f"{nomi} mahsulot {soni}-ta chiqmaydi!")
#         else:
#             print("bunaqa mahsulot yoq!")

#     elif choose == 3:
#         nomi = input("Nimani narxini yangilaymiz: ")

#         if nomi in product:
#             narx = int(input("Yangi narxni kiriting: "))
#             product[nomi][1] = narx   
#             print(f"{nomi} mahsulot narx = {narx} ga yangilandi!")
#         else:
#             print("bunaqa mahsulot yoq!")

#     elif choose == 4:
#         print(product)
#     elif choose == 5:
#         break
#     else:
#         print("Xato input!")





# soz = input("So'z kiriting: ").lower()

# counter = {}

# for harf in soz:
#     if harf in counter:
#         counter[harf] += 1
#     else:
#         counter[harf] = 1

# for harf, soni in counter.items():
#     print(harf, "-", soni)





# ballar = {"Jamila": 85, "Vali": 70, "Malika": 95, "Sardor": 60, "Madina": 90}

# jami = sum(ballar.values())
# ortacha = jami / len(ballar)

# print("O'rtacha ball:", ortacha)

# print("O'rtachadan yuqori talabalar:")

# for ism, ball in ballar.items():
#     if ball > ortacha:
#         print(ism, "-", ball)





# gap = input("Gap kiriting: ").lower()

# sozlar = gap.split()

# counter = {}

# for soz in sozlar:
#     if soz in counter:
#         counter[soz] += 1
#     else:
#         counter[soz] = 1

# eng_kop = max(counter, key = counter.get)

# print("Eng ko'p uchragan so'z:", eng_kop)
# print("Uning soni:", counter[eng_kop])