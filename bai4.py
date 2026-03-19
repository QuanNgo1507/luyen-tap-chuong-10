user_input= input('nhap mot chuoi:')
if not user_input.strip():
    print("loi, ban chua nhap noi dung nao hoac chi nhap 1 khoang trang")
else:
    length=len(user_input)
    print(f"Do dai vua nhap: {length}")