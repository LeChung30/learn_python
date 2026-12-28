"""Kịch bản giảng dạy buổi 14: set, dictionary và bảng băm."""

# Mục tiêu: dùng set để kiểm tra trùng lặp, dùng dictionary để tra cứu
# và đếm tần suất trong thời gian trung bình gần O(1).

# Set lưu các phần tử duy nhất.
attendance = ["An", "Bình", "An", "Chi", "Bình"]
unique_names = set(attendance)
print("Học sinh duy nhất:", unique_names)

# Dùng set để kiểm tra xem một giá trị đã xuất hiện chưa.
def has_duplicate(numbers):
    seen = set()
    for number in numbers:
        if number in seen:
            return True
        seen.add(number)
    return False


print(has_duplicate([4, 7, 4]))
print(has_duplicate([4, 7, 9]))

# Dictionary đếm tần suất từng từ.
def count_words(text):
    frequencies = {}
    for word in text.lower().split():
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies


print(count_words("python vui python hay"))

# Các cấu trúc băm cần khóa có thể băm được; số, chuỗi, tuple phù hợp.
# List thay đổi được nên không dùng làm khóa dictionary.
# Hoạt động: đếm ký tự, tìm phần tử xuất hiện nhiều nhất.
