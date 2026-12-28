"""Kịch bản giảng dạy buổi 7: tìm kiếm, sắp xếp và hiệu quả thuật toán."""

# Thuật toán là một chuỗi bước rõ ràng để giải quyết vấn đề.

# Tìm kiếm tuyến tính kiểm tra lần lượt từng giá trị trong danh sách.
def linear_search(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


print(linear_search([7, 2, 9], 2))
print(linear_search([7, 2, 9], 5))

# Sắp xếp chọn: tìm phần tử nhỏ nhất rồi đưa về đầu phần chưa sắp xếp.
def selection_sort(items):
    sorted_items = items.copy()
    for start_index in range(len(sorted_items)):
        minimum_index = start_index
        for index in range(start_index + 1, len(sorted_items)):
            if sorted_items[index] < sorted_items[minimum_index]:
                minimum_index = index
        sorted_items[start_index], sorted_items[minimum_index] = (
            sorted_items[minimum_index],
            sorted_items[start_index],
        )
    return sorted_items


original_items = [7, 2, 9, 1]
print("Danh sách đã sắp xếp:", selection_sort(original_items))
print("Danh sách ban đầu:", original_items)

# Tìm kiếm tuyến tính cần tối đa n lần kiểm tra, ký hiệu O(n).
# Sắp xếp chọn có hai vòng lặp lồng nhau, xu hướng O(n²).
# Cho học sinh mô phỏng từng bước trên danh sách ngắn trước khi chạy mã.
# Trong ứng dụng thực tế, có thể dùng sorted(items).
