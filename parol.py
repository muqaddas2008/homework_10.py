# 4-Masala
import random
import string

belgilar = string.ascii_letters + string.digits + string.punctuation

parol = ""

for i in range(8):
    belgi = random.choice(belgilar)
    parol += belgi

print("parol: ", parol)    