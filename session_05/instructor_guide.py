"""Kịch bản giảng dạy buổi 5: dictionary và dữ liệu có cấu trúc."""

# Dictionary liên kết một khóa có tên rõ nghĩa với một giá trị.
student = {"name": "An", "class": "10A", "score": 8.5}
print(student["name"], student["score"])

# Cập nhật giá trị và thêm khóa mới.
student["score"] = 9
student["favorite_subject"] = "Tin học"
print(student)

# get() cho phép cung cấp giá trị thay thế khi khóa chưa tồn tại.
print("Email:", student.get("email", "Chưa có thông tin"))

# Dùng list chứa nhiều dictionary để quản lý nhiều học sinh.
students = [
    {"name": "An", "score": 8.5},
    {"name": "Bình", "score": 7},
    {"name": "Chi", "score": 9},
]

for record in students:
    print(record["name"], record["score"])

for record in students:
    if record["score"] >= 8:
        print("Học sinh đạt từ 8 điểm:", record["name"])

if students:
    total_score = sum(record["score"] for record in students)
    print("Điểm trung bình:", total_score / len(students))

# Bài tập: tạo dữ liệu sách; lập danh sách học sinh; thống kê điểm.
# Thử dùng dictionary để đếm tần suất ký tự trong một từ.
