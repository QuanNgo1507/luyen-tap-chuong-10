def tinh_giai_thua(n):
    if n==0 or n==1:
        return 1
    else:
        return n*tinh_giai_thua(n-1)
try:
    so_nhap=int(input('nhap mot so nguyen duong: '))
    if so_nhap<0:
        print("vui long nhap mot so lon hon hoac bang 0")
    else:
        ket_qua=tinh_giai_thua(so_nhap)
        print(f"giai thua cua {so_nhap} la: {ket_qua}")
except ValueError:
    print("Vui long nhap mot so nguyen hop le!")