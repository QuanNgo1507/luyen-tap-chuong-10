s = input("Nhập vào chuỗi cần đảo ngược: ")
dao_nguoc = ""
for i in range(len(s) - 1, -1, -1):
    dao_nguoc += s[i]
print(f"Chuỗi sau khi đảo ngược là: {dao_nguoc}")