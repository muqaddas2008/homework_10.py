# 5-Masala
from datetime import date, datetime

bugun = date.today()
print("Bugun: ", bugun)

hozir = datetime.now()
print("Soat: ", hozir.strftime("%H:%M"))

tugilgan_kunim = date(bugun.year, 7, 18)

if tugilgan_kunim < bugun:
    tugilgan_kunim = date(bugun.year+1, 7,18)

print("Tugilgan kunim: ", tugilgan_kunim)  

kun = (tugilgan_kunim - bugun).days
print("Tug'ilgan kunimgacha: ", kun, "kun")
