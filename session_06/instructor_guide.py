"""Kịch bản giảng dạy buổi 6: hàm, giá trị trả về và kiểm thử."""

# Hàm gom một nhiệm vụ thành khối có tên để có thể gọi lại.
def calculate_average(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


print(calculate_average([8, 6, 10]))
print(calculate_average([]))

# print() hiển thị kết quả; return gửi giá trị về nơi gọi hàm.
def is_even(number):
    return number % 2 == 0


for number in [2, 3, 4]:
    print(number, "là số chẵn:", is_even(number))


def count_even_numbers(numbers):
    count = 0
    for number in numbers:
        if is_even(number):
            count += 1
    return count


print("Số lượng số chẵn:", count_even_numbers([1, 2, 4, 7]))

# Khi kiểm thử, thử danh sách thông thường, chỉ có một phần tử và danh sách rỗng.
# Khi gặp lỗi, đọc loại lỗi và dòng được thông báo; kiểm tra type(value).
# Bài tập: viết hàm tìm số lớn nhất và quyết định cách xử lý danh sách rỗng.
