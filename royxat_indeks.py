# 2-Masala
royxat = ["daftar", "ruchka", "qalam", "chizgich"]

try:
    indeks = int(input("Indeksni kiriting: "))
    print(royxat[indeks])

except IndexError:
    print("Bunday indeks mavjud emas!")
except ValueError:
    print("Notogri son kiritdingiz!")
finally:
    print("Dastur tugadi!")    