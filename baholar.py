with open("baholar.txt", encoding="utf-8") as baholar:
    qatorlar = baholar.readlines()

for i in qatorlar:
    ism, ball = i.strip().split(",")
    ball = int(ball)

    if ball >= 60:
        with open("otganlar.txt", "a", encoding="utf-8") as baholar:
            baholar.write(ism + "," + str(ball) + "\n")
    else:
        with open("qoldi.txt", "a", encoding="utf-8") as baholar:
            baholar.write(ism + "," + str(ball) + "\n")        