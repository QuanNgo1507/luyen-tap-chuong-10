input_string=input("nhap mot chuoi bat ki: ")
char_to_count=input("nhap vao ki tu muon dem: ")
if len(char_to_count)>0:
    target_char=char_to_count[0]
    count = input_string.count(target_char)
    print(f"ki tu '{target_char}' xuat hien {count} lan trong chuoi")
else:
    print("ban chua nhap ki tu nao de dem!")