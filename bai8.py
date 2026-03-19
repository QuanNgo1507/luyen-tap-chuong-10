strings = []
print("Hãy nhập vào 5 chuỗi bất kỳ:")
for i in range(5):
    s = input(f"Chuỗi thứ {i + 1}: ")
    strings.append(s)
print("\n--- BẮT ĐẦU SẮP XẾP (BUBBLE SORT - ĐỘ DÀI GIẢM DẦN) ---\n")
n = len(strings)
for i in range(n):
    swapped = False
    print(f"Lần lặp lớn thứ {i + 1}:")
    for j in range(0, n - i - 1):
        if len(strings[j]) < len(strings[j + 1]):
            strings[j], strings[j + 1] = strings[j + 1], strings[j]
            swapped = True
            print(
                f"  -> Đổi chỗ: '{strings[j + 1]}' (len={len(strings[j + 1])}) với '{strings[j]}' (len={len(strings[j])})")
        else:
            print(f"  -> Giữ nguyên: '{strings[j]}' và '{strings[j + 1]}'")
    print(f"  => Trạng thái hiện tại: {strings}\n")
    if not swapped:
        break
print("--- KẾT QUẢ CUỐI CÙNG ---")
for idx, s in enumerate(strings):
    print(f"{idx + 1}. {s} (Độ dài: {len(s)})")