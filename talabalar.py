talabalar = [("Ali", 85), ("Vali", 92), ("Aziza", 78)]

for ism, ball in talabalar:
    print(f"{ism}: {ball}")

eng = talabalar[0]
for t in talabalar:
    if t[1] > eng[1]:
        eng = t

print("Eng yuqori:", eng[0])

print(sum(talabalar) / 3)

# ortacha = (talabalar[0][1] + talabalar[1][1] + talabalar[2][1]) / 3

print(f"Ortacha ball: {ortacha:.2f}")

# print("Yaxlitlangan qiymat: ", round(ortacha))
