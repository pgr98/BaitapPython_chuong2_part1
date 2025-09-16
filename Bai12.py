bill = float(input("Nhập tiền bữa ăn (VNĐ): "))
tip = 0.18 * bill   # tiền boa = 18% của tiền bữa ăn (không bao gồm thuế)
tax = 0.05 * bill   # tiền thuế = 5% của tiền bữa ăn
total = bill + tip + tax
print(f"Tiền bữa ăn = {bill:.2f}")
print(f"Tiền boa (18%) = {tip:.2f}")
print(f"Tiền thuế (5%) = {tax:.2f}")
print(f"Tổng phải trả = {total:.2f}")