S = input("Nhap Chuoi: ")

#1 xoa khoang trang dau cuoi
S = S.strip()

#2 xoa khoang trang du
words = S.split()
S = " ".join(words)

#3 xoa space truoc dau
S = S.replace(" ,", " ,")
S = S.replace(".", ".")
print("ket qua: ",S)