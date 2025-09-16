import math

d = float(input("Nhập chiều cao d (m): "))
vi = 0
a = 9.8

vf = math.sqrt(vi**2 + 2*a*d)

print("Vận tốc khi chạm đất:", vf, "m/s")
