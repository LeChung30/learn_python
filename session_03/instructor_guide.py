"""Kịch bản giảng dạy buổi 3: vòng lặp, đếm và tính tổng."""

# Dẫn nhập: không nên sao chép cùng một lệnh nhiều lần.

# range(1, 6) tạo các số 1, 2, 3, 4, 5.
for number in range(1, 6):
    print(number)

# Tích lũy kết quả: khởi tạo total trước vòng lặp.
total = 0
for number in range(1, 6):
    total += number
print("Tổng các số từ 1 đến 5:", total)

# Dùng biến đếm khi cần đếm những giá trị thỏa điều kiện.
multiple_count = 0
for number in range(1, 11):
    if number % 3 == 0:
        multiple_count += 1
print("Số lượng bội số của 3:", multiple_count)

# while tiếp tục chạy khi điều kiện còn đúng.
# Cần cập nhật biến liên quan đến điều kiện để vòng lặp có thể kết thúc.
counter = 1
while counter <= 3:
    print("Giá trị hiện tại:", counter)
    counter += 1

# Kiểm tra số nguyên tố bằng cách tìm ước trong các số nhỏ hơn number.
number = 17
is_prime = number >= 2
for divisor in range(2, number):
    if number % divisor == 0:
        is_prime = False
print(number, "là số nguyên tố:", is_prime)

# Bài tập: bảng cửu chương; cộng số đến khi nhập 0; tính tổng chữ số.
# Khi chữa bài, yêu cầu học sinh lần theo giá trị biến qua từng vòng lặp.
