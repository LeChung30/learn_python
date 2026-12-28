"""Kịch bản giảng dạy buổi 1: làm quen với Python từ con số 0."""

# Mục tiêu: học sinh chạy được chương trình đầu tiên và nhận biết biến,
# kiểu dữ liệu, toán tử, điều kiện và vòng lặp.
# Cách dạy: cho học sinh dự đoán kết quả trước khi chạy từng phần.

# 1. Chương trình được thực hiện lần lượt từ trên xuống dưới.
print("Xin chào! Đây là chương trình Python đầu tiên.")
print("Mỗi lệnh print hiển thị nội dung lên màn hình.")

# 2. Biến là tên gọi gắn với một giá trị.
student_name = "Linh"
student_age = 15
test_score = 8.5
print(f"Năm sau, {student_name} sẽ {student_age + 1} tuổi.")
print("Điểm kiểm tra:", test_score)

# Gợi ý: dùng type() để quan sát kiểu dữ liệu của từng biến.
print(type(student_name), type(student_age), type(test_score), type(True))

# 3. Các toán tử số học cơ bản.
first_number = 17
second_number = 5
print("Cộng:", first_number + second_number)
print("Trừ:", first_number - second_number)
print("Nhân:", first_number * second_number)
print("Chia:", first_number / second_number)
print("Chia lấy phần nguyên:", first_number // second_number)
print("Số dư:", first_number % second_number)
print("Lũy thừa:", 3**2)

# 4. Dấu = gán giá trị; dấu == dùng để so sánh hai giá trị.
score = 7
if score >= 5:
    print("Đạt yêu cầu.")
else:
    print("Cần luyện tập thêm.")

# Hỏi học sinh: nếu đổi score thành 4 thì chương trình chạy nhánh nào?

# 5. Dùng for khi biết trước số lần lặp.
for attempt in range(1, 4):
    print("Lần luyện tập:", attempt)

# range(1, 4) tạo các giá trị 1, 2, 3; điểm cuối không được tính.

# 6. Dùng while khi việc lặp phụ thuộc vào một điều kiện.
counter = 1
while counter <= 3:
    print("Lượt:", counter)
    counter += 1

# Thực hành:
# - Đổi tên, tuổi và điểm; dự đoán rồi quan sát kết quả.
# - Thử điều kiện score >= 8 với các giá trị 7 và 9.
# - Tạo biến total và tính tổng các số từ 1 đến 5 bằng for.
# Nhắc học sinh: thụt lề nhất quán, có dấu : sau câu lệnh điều khiển,
# và chuyển kiểu dữ liệu trả về từ input() trước khi tính toán.
