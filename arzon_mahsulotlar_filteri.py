from functools import reduce
mahsulotlar = {"olma": 15000, "telefon": 2000000, "non": 4000, "kitob": 80000, "daftar": 12000}
natija = reduce(lambda jami, narx: jami + narx if narx < 100000 else jami, mahsulotlar.values(), 0)
print("Jami narx: ", natija)