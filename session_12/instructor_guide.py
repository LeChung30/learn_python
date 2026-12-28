"""Kịch bản giảng dạy buổi 12: mảng, tổng tiền tố và hai con trỏ."""

# Mục tiêu: trả lời nhanh truy vấn tổng đoạn và dùng hai con trỏ
# cho bài toán trên danh sách đã sắp xếp.

# Tổng tiền tố lưu tổng từ đầu danh sách đến mỗi vị trí.
def build_prefix_sums(numbers):
    prefix = [0]
    for number in numbers:
        prefix.append(prefix[-1] + number)
    return prefix


def range_sum(prefix, left, right):
    """Return the sum on the half-open interval [left, right)."""
    return prefix[right] - prefix[left]


scores = [7, 8, 5, 10, 6]
prefix = build_prefix_sums(scores)
print("Tổng điểm ở vị trí 1 đến 3:", range_sum(prefix, 1, 4))

# Sau khi chuẩn bị O(n), mỗi truy vấn tổng đoạn chỉ cần O(1).
# Quy ước đoạn [left, right) gồm left nhưng không gồm right.

# Hai con trỏ tìm hai số có tổng bằng target trong danh sách tăng dần.
def two_sum_sorted(numbers, target):
    left = 0
    right = len(numbers) - 1
    while left < right:
        current_sum = numbers[left] + numbers[right]
        if current_sum == target:
            return left, right
        if current_sum < target:
            left += 1
        else:
            right -= 1
    return None


print(two_sum_sorted([1, 2, 4, 6, 9], 10))

# Hai con trỏ chỉ đúng vì danh sách đã tăng dần.
# Bài tập: tìm đoạn có tổng; xử lý danh sách rỗng và đoạn không hợp lệ.
