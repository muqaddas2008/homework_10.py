def harf_soni(matn, harf):
    sanoq= 0

    for belgi in matn:
        if belgi == harf:
            sanoq += 1

    return sanoq      

print(harf_soni("assalom", "s") )   