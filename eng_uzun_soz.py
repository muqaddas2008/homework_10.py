from functools import reduce
sozlar = ["olma", "tarvuz", "nok"]
natija = reduce(lambda a, b: a if len(a) > len(b) else b, sozlar)
print(natija)