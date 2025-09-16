import math

a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))

print("Tổng:", a + b)
print("Hiệu:", a - b)
print("Tích:", a * b)

if b != 0:
    print("Thương:", a / b)
    print("Phần dư:", a % b)
else:
    print("Thương: Không xác định (chia cho 0)")
    print("Phần dư: Không xác định (chia cho 0)")

if a > 0:
    print("log10(a):", math.log10(a))
else:
    print("log10(a): Không xác định (a <= 0)")

print("Lũy thừa a^b:", a ** b)
