"""Kịch bản giảng dạy buổi 10: dự án tổng kết quản lý điểm học sinh."""

# Yêu cầu học sinh mô tả dữ liệu và chức năng trước khi viết mã.
students = [
    {"name": "An", "score": 8.5},
    {"name": "Bình", "score": 7.0},
    {"name": "Chi", "score": 9.0},
]


def is_valid_score(score):
    return 0 <= score <= 10


def calculate_average(student_list):
    if not student_list:
        return None
    total_score = sum(student["score"] for student in student_list)
    return total_score / len(student_list)


def find_student(student_list, target_name):
    for student in student_list:
        if student["name"].lower() == target_name.strip().lower():
            return student
    return None


def rank_students(student_list):
    return sorted(
        student_list,
        key=lambda student: student["score"],
        reverse=True,
    )


for student in students:
    print(student["name"], "điểm hợp lệ:", is_valid_score(student["score"]))

print("Điểm trung bình:", calculate_average(students))
print("Kết quả tìm kiếm:", find_student(students, " AN "))
print("Xếp hạng:", rank_students(students))

# Kiểm thử: danh sách rỗng; điểm -1, 0, 10, 11; tên không tồn tại.
# Đánh giá: chức năng và dữ liệu hợp lệ (4); chia hàm (2);
# xử lý trường hợp biên (2); trình bày và kiểm thử (2).
