a = int(input("a ni kiriting: "))
b = int(input("b ni kiriting: "))

t = (b, a)
a, b = t

b = a

print(a, b)
print(t)