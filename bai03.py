quantity = int(input("Nhập số lượng hóa đơn trong ca: "))

max_bill = 0
min_bill = 0

for item in range(1, quantity + 1):
    money = float(input(f"Nhập giá trị hóa đơn thứ {item}: "))

    if item == 1:
        max_bill = money
        min_bill = money
    else:
        if money > max_bill:
            max_bill = money

        if money < min_bill:
            min_bill = money

print("Hóa đơn lớn nhất:", max_bill)
print("Hóa đơn nhỏ nhất:", min_bill)