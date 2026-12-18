# def kv_perimetri (x):
#     return 4 * x

# a = kv_perimetri (5)
# print("a = ", a)



# def katta(a, b):
#     if a > b:
#         return a
#     else:
#         return b

# print(katta(7, 12))    



# def salom(ism, til = "uz"):
#     if til == "uz":
#         return "Salom, " + ism
#     elif til == "en":
#         return "Hello, " + ism

# print(salom("Ali"))
# print(salom("Ali", til = "en"))    



# def yosh_toifa(yosh):
#     if yosh >= 0 and yosh <= 12:
#         return "bola"
#     elif yosh >= 13 and yosh <=17:
#         return "osmir"
#     elif yosh >= 18:
#         return "kattalar"
#     else:
#         return "Notogri yosh!"

# print(yosh_toifa(15))  



def ortacha(sonlar):
    jami = sum(sonlar)
    natija = jami / len(sonlar)
    return natija

print(ortacha([4,5,3]))
