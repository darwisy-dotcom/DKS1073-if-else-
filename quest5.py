status = int(input("masukkan '1' jika anda staff atau '2' jika bukan staff"))
if status == 1:
    access = int(input("masukkan access level"))
    if access >= 5:
        print("Access granted")
    else:
        print("Access denied: insufficient level")
else:
    print(" Access denied: staff only")