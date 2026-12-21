from functools import reduce

sozlar = ["Men", "Python", "organyabman"]

natija = reduce(lambda a, b: a + " " + b, sozlar)

print(natija)