"""Kịch bản giảng dạy buổi 4: chuỗi và danh sách."""

# Chuỗi lưu văn bản; strip() loại bỏ khoảng trắng ở hai đầu.
student_name = "  mai anh  ".strip()
print(student_name)
print(student_name.upper())
print("Số ký tự:", len(student_name))
print("Ký tự đầu tiên:", student_name[0])

# split() tách dữ liệu theo dấu cách; int() chuyển chuỗi thành số nguyên.
input_line = "4 7 9"
numbers = [int(value) for value in input_line.split()]
print("Danh sách số:", numbers)

# List lưu nhiều giá trị; append() thêm một giá trị vào cuối danh sách.
scores = [8, 6.5, 9]
scores.append(7)
print("Số lượng điểm:", len(scores))
print("Tổng điểm:", sum(scores))
print("Điểm trung bình:", sum(scores) / len(scores))

# Duyệt danh sách để lọc những điểm đạt điều kiện.
high_scores = []
for score in scores:
    if score >= 8:
        high_scores.append(score)
print("Điểm từ 8 trở lên:", high_scores)

# Nhắc học sinh: chỉ số phần tử bắt đầu từ 0.
# Cần kiểm tra danh sách rỗng trước khi tính trung bình.
# Bài tập: nhập năm số, đếm số chẵn và tìm giá trị lớn nhất bằng vòng lặp.
