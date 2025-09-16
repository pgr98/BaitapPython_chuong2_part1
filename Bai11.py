L = float(input("Nhập chiều dài cánh đồng (m): "))
W = float(input("Nhập chiều rộng cánh đồng (m): "))
area = L * W
#  1 Mẫu Anh = 43560 (theo đề)
Mau_anh = 43560.0
area_mau = area / Mau_anh
print(f"Diện tích cánh đồng = {area:.2f} mét vuông")
print(f"Tương đương = {area_mau:.4f} Mẫu Anh")