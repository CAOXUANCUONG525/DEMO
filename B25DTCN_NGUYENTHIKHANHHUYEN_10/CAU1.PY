# Nhập dữ liệu từ bàn phím
server_name = input("Nhập tên máy chủ (Server): ")
partition_code = input("Nhập mã phân vùng mạng: ")

# 1. Xác định cấp độ bảo mật
if partition_code and partition_code[0] in ['S', 'P']:
    security_level = "Nội bộ cao"
elif partition_code and partition_code[0] in ['D', 'G']:
    security_level = "Nghiêm ngặt"
else:
    security_level = "Công cộng"

# In ra màn hình thông báo dạng chuẩn (viết hoa toàn bộ tên server)
print(f"Máy chủ {server_name.upper()} được xếp vào nhóm bảo mật {security_level}.")

# 2. Tính tổng số ký tự của chuỗi tên máy chủ (không đếm khoảng trắng)
total_chars = len(server_name.replace(" ", ""))
print(f"Tổng số ký tự của chuỗi tên máy chủ (không tính khoảng trắng): {total_chars}")