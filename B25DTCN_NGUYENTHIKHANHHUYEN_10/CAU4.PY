# Nhập chuỗi các số nguyên từ bàn phím phân tách bằng dấu cách
input_str = input("Nhập các số nguyên phân tách bằng một dấu cách: ")

# 1. Chuyển đổi chuỗi nhập vào thành một danh sách (List) các số nguyên
numbers = [int(x) for x in input_str.split()]

# Khởi tạo 2 danh sách con
danh_sach_1 = []
danh_sach_2 = []

# 2. Sử dụng vòng lặp và câu lệnh điều kiện để lọc dữ liệu
for num in numbers:
    # Danh sách 1: Số chẵn âm nhỏ hơn hoặc bằng -6
    if num % 2 == 0 and num <= -6:
        danh_sach_1.append(num)
        
    # Danh sách 2: Số chia hết cho 9 (bao gồm cả số âm, dương và số 0)
    if num % 9 == 0:
        danh_sach_2.append(num)

# 3. In ra cả 2 danh sách con cùng với số lượng phần tử tương ứng
print(f"Danh sách 1 (số chẵn âm <= -6): {danh_sach_1} | Số lượng phần tử: {len(danh_sach_1)}")
print(f"Danh sách 2 (số chia hết cho 9): {danh_sach_2} | Số lượng phần tử: {len(danh_sach_2)}")