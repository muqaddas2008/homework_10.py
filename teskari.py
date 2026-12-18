n = int(input("Nechta son kiritasiz: "))

s =[]

for i in range(n):
    son = int(input("Sonni kiriting: "))
    s.append(son)

print(sorted(s))
print(s)    

s.sort()
print(s)

s.sort(reverse=True)
print(s)

