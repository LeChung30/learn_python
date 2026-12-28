"""Kịch bản giảng dạy buổi 2: biểu thức điều kiện và rẽ nhánh."""

# Ôn lại biến, phép so sánh và cấu trúc if/else của buổi 1.
# Dẫn nhập bằng câu hỏi: những điều kiện nào cho phép mượn sách?

student_age = 16
print(student_age >= 15)
print(student_age == 16)
print(student_age != 16)

# and yêu cầu mọi điều kiện đều đúng; or yêu cầu ít nhất một điều kiện đúng.
has_library_card = True
can_borrow_book = student_age >= 12 and has_library_card
print("Được phép mượn sách:", can_borrow_book)

# not đảo giá trị đúng/sai. Có thể dùng chuỗi điều kiện có giới hạn.
score = 7.5
if not 0 <= score <= 10:
    print("Điểm không hợp lệ.")
elif score >= 8:
    print("Xếp loại: Tốt.")
elif score >= 5:
    print("Xếp loại: Đạt.")
else:
    print("Xếp loại: Cần cố gắng.")

# Thảo luận: tại sao kiểm tra score >= 5 trước score >= 8 lại không đúng?

# Ví dụ kiểm tra năm nhuận.
year = 2024
is_leap_year = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)
if is_leap_year:
    print(year, "là năm nhuận.")
else:
    print(year, "không phải là năm nhuận.")

# Hoạt động: liệt kê trường hợp trước khi viết điều kiện phân loại điểm.
# Thử kiểm tra điểm -1, 0, 5, 8 và 11.
# Bài tập: tìm số lớn nhất trong ba số bằng cấu trúc if.
