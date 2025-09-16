M = float(input("Nhập khối lượng nước M (gram): "))
dT = float(input("Nhập ΔT (°C): "))

C = 4.186
J_TO_KWH = 2.777e-7
PRICE = 8.9

Q = M * C * dT
Q_kwh = Q * J_TO_KWH
cost = Q_kwh * PRICE

print("Năng lượng:", Q, "J")
print("Đổi ra kWh:", Q_kwh)
print("Chi phí:", cost, "cents")
