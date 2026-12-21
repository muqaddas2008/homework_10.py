amallar = {"+": lambda a, b: a+b, "-": lambda a, b: a-b, "*": lambda a, b: a*b, "/": lambda a, b: a/b, "**": lambda a, b: a**b}

a = float(input(" a = "))
amal = input("Amalni kiriting: ")
b = float(input(" b = "))

if amal == "/" and b == 0:
    print("Sonni 0 ga bolish mumkin emas!")
elif amal in amallar:
    natija = amallar[amal](a, b)    
    print("Natija: ", natija)
else:
    print("Bunday amal mavjud emas!")    
