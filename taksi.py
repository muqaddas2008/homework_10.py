import datetime
def taksi(km, tun = False):
    narx = 6000 + km * 2500

    if tun == True:
        narx = narx * 1.2

    return narx

print(datetime.datetime.utcnow())

print(taksi(4))
print(taksi(10, True))