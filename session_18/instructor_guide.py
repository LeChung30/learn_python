"""Kịch bản giảng dạy buổi 18: quy hoạch động và dự án tổng kết."""

# Mục tiêu: nhận diện trạng thái con lặp lại; ghi nhớ kết quả đã tính;
# vận dụng vào bài toán tối ưu đơn giản.

# Fibonacci đệ quy ngây thơ tính lại cùng trạng thái rất nhiều lần.
# Quy hoạch động lưu kết quả để mỗi trạng thái chỉ tính một lần.
def fibonacci(number):
    if number < 0:
        raise ValueError("Chỉ nhận số nguyên không âm.")
    values = [0, 1]
    for index in range(2, number + 1):
        values.append(values[index - 1] + values[index - 2])
    return values[number]


print("Fibonacci thứ 10:", fibonacci(10))

# Bài toán: tìm số đồng xu ít nhất để tạo amount.
# Giả định danh sách coins không rỗng và các mệnh giá là số nguyên dương.
def minimum_coins(coins, amount):
    unreachable = amount + 1
    best = [0] + [unreachable] * amount
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                best[value] = min(best[value], best[value - coin] + 1)
    if best[amount] == unreachable:
        return None
    return best[amount]


print("Số xu ít nhất:", minimum_coins([1, 3, 4], 6))

# Dự án cuối khóa: cho một mạng lưới phòng học, tìm đường đi ít cạnh nhất;
# hoặc dùng quy hoạch động để chọn cách đạt tổng điểm/mục tiêu tối ưu.
# Đánh giá: phân rã bài toán, tính đúng, kiểm thử biên, giải thích độ phức tạp.
