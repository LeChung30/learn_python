"""Kịch bản giảng dạy buổi 8: đọc và ghi tệp, xử lý dữ liệu lỗi."""

# Tệp giúp lưu dữ liệu để dùng lại sau khi chương trình kết thúc.
# with tự đóng tệp; UTF-8 hỗ trợ văn bản tiếng Việt.
sample_data = "An,8.5\nBình,7\nChi,9\n"
with open("sample_scores.txt", "w", encoding="utf-8") as file:
    file.write(sample_data)

scores = []
with open("sample_scores.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        line = line.strip()
        if not line:
            continue
        try:
            student_name, score_text = line.split(",")
            scores.append(float(score_text))
            print(student_name, scores[-1])
        except ValueError:
            print(f"Bỏ qua dòng {line_number} vì dữ liệu không đúng định dạng.")

if scores:
    print("Điểm trung bình:", sum(scores) / len(scores))
else:
    print("Không có điểm hợp lệ để tính.")

# Thử thêm một dòng không chứa điểm số để quan sát ValueError.
# Chỉ bắt lỗi cụ thể; không dùng except chung để che các lỗi khác.
# Có thể mở rộng bằng cách xử lý riêng FileNotFoundError.
