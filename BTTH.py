
try:
    n = int(input("Nhập số lượng nhân viên: "))
except Exception:
    print("Dữ liệu không hợp lệ")

for i in range(n):
    name = input(f"Nhập tên nhân viên thứ {i+1}: ")
    try:
        days = int(input("Nhập số ngày làm việc (0-22): "))
    except Exception:
        print("Dữ liệu không hợp lệ")
        continue

    if days < 0 or days > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")

    
    print(f"{"*" * days}")

    if days >= 18:
        print("Làm việc chăm chỉ")
    elif days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")

