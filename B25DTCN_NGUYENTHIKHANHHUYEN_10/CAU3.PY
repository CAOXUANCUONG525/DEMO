# Nhập số GB lưu lượng băng thông đã dùng vượt mức
over_gb = float(input("Nhập số GB lưu lượng băng thông vượt mức: "))

# Tính toán tiền phạt theo các cấu trúc rẽ nhánh
if over_gb < 100:
    total_fine = 80000
elif over_gb < 500:
    total_fine = 80000 + (over_gb - 100) * 1500
else:
    total_fine = 800000

# In ra màn hình kết quả
print(f"Tổng số tiền phí phạt băng thông phải thanh toán: {total_fine:,.1f} VND")