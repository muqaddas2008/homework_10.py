soni = 0

while True:
    gap = input("Gap yozing: ")

    if gap == "Chiqish":
        break

    with open("kundalik.txt", "a", encoding="utf-8") as kundalik:
        kundalik.write(gap + "\n")

        soni += 1

print("Jami gaplar: ", soni)        