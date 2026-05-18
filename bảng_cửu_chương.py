# Bài 9: In bảng cửu chương
# Nhập một số n từ 1 đến 9, in ra bảng cửu chương của n từ n x 1 đến n x 10.

n = int(input("Nhập môt số từ 1 đến 9: "))

if 1 <= n <= 9:
    print(f"Bảng cửu chương của {n}")
    for i in range(1,11):
        print(f"{n} x {i}= {n*i}")
else:
    print("bạn phải nhập từ 1 đến 9")

for n in range(1, 10):  # Bảng từ 1 đến 9
    print(f"Bảng cửu chương của {n}:")
    for i in range(1, 11):  # Nhân từ 1 đến 10
        print(f"{n} x {i} = {n * i}")
    print()  # Dòng trống sau mỗi bảng cho dễ đọc
