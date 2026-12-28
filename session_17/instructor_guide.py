"""Kịch bản giảng dạy buổi 17: đồ thị, BFS và DFS."""

# Mục tiêu: biểu diễn mạng lưới bằng danh sách kề; duyệt bằng BFS/DFS.
# Ví dụ đồ thị vô hướng: mỗi cạnh phải được thêm theo cả hai chiều.
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D"],
}

# BFS dùng queue và tìm số cạnh ít nhất trong đồ thị không trọng số.
from collections import deque


def breadth_first_search(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


print("Thứ tự BFS:", breadth_first_search(graph, "A"))

# DFS đi sâu hết mức có thể trước khi quay lại.
def depth_first_search(graph, start):
    visited = set()
    order = []

    def visit(node):
        visited.add(node)
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visit(neighbor)

    visit(start)
    return order


print("Thứ tự DFS:", depth_first_search(graph, "A"))

# Thứ tự cụ thể phụ thuộc thứ tự hàng xóm trong dữ liệu.
# Bài tập: kiểm tra có đường đi giữa hai đỉnh; tìm khoảng cách ngắn nhất.
