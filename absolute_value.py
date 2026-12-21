def qollash(f, royxat):
    natija = []

    for son in royxat:
        natija.append(f(son))

    return natija

print(qollash(abs, [-2, 3]))    