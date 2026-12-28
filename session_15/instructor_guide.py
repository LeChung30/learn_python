"""Kịch bản giảng dạy buổi 15: sắp xếp và tìm kiếm nhị phân."""

# Mục tiêu: phân biệt sắp xếp tăng/giảm, dùng key và tìm kiếm nhị phân
# trên dữ liệu đã sắp xếp.

scores = [7, 10, 6, 8, 9]
print("Tăng dần:", sorted(scores))
print("Giảm dần:", sorted(scores, reverse=True))

students = [
    {"name": "An", "score": 8},
    {"name": "Bình", "score": 9},
    {"name": "Chi", "score": 7},
]
ranked = sorted(students, key=lambda student: student["score"], reverse=True)
print("Xếp hạng:", ranked)

# Tìm kiếm nhị phân loại bỏ một nửa khoảng tìm kiếm sau mỗi lần so sánh.
def binary_search(sorted_items, target):
    left = 0
    right = len(sorted_items) - 1
    while left <= right:
        middle = (left + right) // 2
        if sorted_items[middle] == target:
            return middle
        if sorted_items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


ordered_numbers = [2, 4, 7, 9, 12, 18, 21]
print(binary_search(ordered_numbers, 12))
print(binary_search(ordered_numbers, 5))

# Điều kiện bắt buộc: dữ liệu đầu vào đã sắp xếp.
# Độ phức tạp tìm kiếm nhị phân O(log n); tìm tuyến tính O(n).
# Thực hành: vẽ các khoảng left, middle, right khi tìm 18.
