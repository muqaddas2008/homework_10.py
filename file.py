def nusxa(manba: list, nishon):
    if manba == []:
        return False
    
    nishon = manba
    nishon.reverse()
    print(nishon)
    return True

with open("files.txt", encoding="utf-8") as f:
    manba = f.readlines()
    print(manba)

    nishon = []   
    result = nusxa(manba, nishon)
    if result == True:
        print("Manba muvofaqiyatli kuchirildi")
    else:
        print("Manba muvofaqiyatsiz kuchirildi!")
