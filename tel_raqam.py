# 1-Masala
while True:
     
    tel_raqam =  input("Telefon raqam kriting: ")

    if len(tel_raqam) != 9 or not tel_raqam.isdigit():
        print("Notogri raqam! 9 ta raqam kiriting!")
    else:
        print("Tel. raqam togri: ", tel_raqam)
        break    