
# Khởi tạo danh sách ban đầu
nhiet_do = [22.5, 26.0, 19.8, 28.5, 24.0, 21.3]

# 1. Thêm 25.5 vào cuối và chèn 20.0 vào vị trí chỉ mục (index) thứ 1
nhiet_do.append(25.5)
nhiet_do.insert(1, 20.0)

# 2. Sắp xếp lại danh sách theo thứ tự tăng dần và in ra màn hình
nhiet_do.sort()
print("Danh sách nhiệt độ sau khi sắp xếp tăng dần:", nhiet_do)

# 3. Tạo một Tuple gồm 2 phần tử lưu trữ chỉ số nhiệt độ cao nhất và thấp nhất
max_temp = max(nhiet_do)
min_temp = min(nhiet_do)
temp_tuple = (max_temp, min_temp)

# In Tuple ra màn hình
print("Tuple (Cao nhất, Thấp nhất):", temp_tuple)