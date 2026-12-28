"""Kịch bản giảng dạy buổi 16: đệ quy và quay lui."""

# Mục tiêu: nhận diện bài toán có thể chia thành bài toán nhỏ cùng dạng;
# nắm điều kiện dừng và trạng thái cần khôi phục khi quay lui.

# Đệ quy phải có điều kiện dừng để không gọi vô hạn.
def factorial(number):
    if number < 0:
        raise ValueError("Giai thừa chỉ xác định cho số nguyên không âm.")
    if number <= 1:
        return 1
    return number * factorial(number - 1)


print("5! =", factorial(5))

# Bài toán chọn các số có tổng bằng target.
def find_subsets(numbers, target):
    solutions = []

    def search(index, current_sum, chosen):
        if current_sum == target:
            solutions.append(chosen.copy())
            return
        if index == len(numbers) or current_sum > target:
            return

        chosen.append(numbers[index])
        search(index + 1, current_sum + numbers[index], chosen)
        chosen.pop()
        search(index + 1, current_sum, chosen)

    search(0, 0, [])
    return solutions


print(find_subsets([2, 3, 5], 5))

# Quay lui: chọn, thử đi tiếp, rồi hoàn tác lựa chọn.
# Ví dụ này giả định các số không âm do nhánh cắt current_sum > target.
# Bài tập: liệt kê mọi chuỗi nhị phân độ dài n.
