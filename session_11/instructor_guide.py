"""Kịch bản giảng dạy buổi 11: tư duy thuật toán và độ phức tạp."""

# Đối tượng: học sinh đã hoàn thành 10 buổi Python nhập môn.
# Mục tiêu: mô tả lời giải theo bước, phân biệt O(1), O(n), O(n^2),
# và chọn thuật toán phù hợp với kích thước dữ liệu.

# Bắt đầu bằng một câu hỏi: tìm một tên trong danh sách lớp bằng cách nào?
def linear_search(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


print(linear_search([12, 4, 9, 2], 9))

# Tìm tuyến tính có thể phải kiểm tra mọi phần tử.
# Nếu danh sách có n phần tử, số phép so sánh tăng theo n: O(n).
# Thêm một ví dụ O(1): truy cập list bằng chỉ số.
numbers = [10, 20, 30, 40]
print("Truy cập chỉ số 2:", numbers[2])

# So sánh bằng hai vòng lặp: số cặp tăng xấp xỉ n*n.
def count_pairs(size):
    count = 0
    for first_index in range(size):
        for second_index in range(size):
            count += 1
    return count


print("Số cặp với n=4:", count_pairs(4))

# Hướng dẫn cách đọc Big O:
# - Bỏ qua hệ số hằng: 3n + 4 vẫn là O(n).
# - Giữ thành phần tăng nhanh nhất: n^2 + n là O(n^2).
# - Big O mô tả xu hướng tăng, không phải thời gian chính xác theo giây.

# Hoạt động: học sinh đếm phép so sánh trên danh sách có 4 rồi 8 phần tử.
# Hỏi khi nào cần tối ưu: khi dữ liệu lớn hoặc chương trình chạy quá chậm.
