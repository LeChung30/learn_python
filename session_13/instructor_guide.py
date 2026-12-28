"""Kịch bản giảng dạy buổi 13: stack và queue."""

# Mục tiêu: chọn cấu trúc theo thứ tự thêm/lấy dữ liệu.
# Stack: vào sau, ra trước (LIFO). Queue: vào trước, ra trước (FIFO).

# Stack dùng list: append để thêm, pop để lấy phần tử trên cùng.
stack = []
for page in ["trang 1", "trang 2", "trang 3"]:
    stack.append(page)
print("Lấy khỏi stack:", stack.pop())
print("Stack còn lại:", stack)

# Bài toán dấu ngoặc: mỗi dấu mở cần một dấu đóng tương ứng.
def has_balanced_parentheses(text):
    stack = []
    matching = {")": "(", "]": "[", "}": "{"}
    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in matching:
            if not stack or stack.pop() != matching[character]:
                return False
    return not stack


print(has_balanced_parentheses("([{}])"))
print(has_balanced_parentheses("([)]"))

# Queue dùng collections.deque; không dùng pop(0) trên list cho queue lớn,
# vì việc dời các phần tử còn lại tốn thời gian.
from collections import deque

queue = deque(["An", "Bình"])
queue.append("Chi")
print("Phục vụ:", queue.popleft())
print("Đang chờ:", list(queue))

# Hoạt động: mô phỏng hàng chờ mượn sách và chức năng Undo.
# Kiểm thử dấu ngoặc: chuỗi rỗng, chỉ có dấu mở, sai thứ tự, lồng nhau.
