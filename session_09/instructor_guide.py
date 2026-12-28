"""Kịch bản giảng dạy buổi 9: dự án trò chơi hỏi đáp."""

# Dự án kết hợp list, dictionary, vòng lặp, điều kiện và hàm.
# Giáo viên hướng dẫn học sinh tự bổ sung tối thiểu ba câu hỏi.
questions = [
    {
        "prompt": "Lệnh nào hiển thị nội dung lên màn hình?",
        "choices": ["A. input", "B. print", "C. len"],
        "answer": "B",
    },
    {
        "prompt": "Kết quả của 9 % 4 là bao nhiêu?",
        "choices": ["A. 1", "B. 2", "C. 3"],
        "answer": "A",
    },
]


def play_quiz(question_list, submitted_answers):
    score = 0
    for question in question_list:
        print("\n" + question["prompt"])
        for choice in question["choices"]:
            print(choice)

        answer = submitted_answers.pop(0).strip().upper()
        print("Câu trả lời:", answer)
        if answer == question["answer"]:
            print("Chính xác!")
            score += 1
        else:
            print("Chưa chính xác. Đáp án đúng:", question["answer"])
    return score


# Dùng câu trả lời mẫu để giáo viên chạy thử mà không cần nhập tương tác.
final_score = play_quiz(questions, ["b", "c"])
print(f"\nKết quả: {final_score}/{len(questions)} câu đúng.")

# Thực hành: thêm câu hỏi và kiểm tra đáp án chữ thường, sai hoặc có khoảng trắng.
# Mở rộng: dùng input() và lặp lại nếu đáp án không thuộc A, B hoặc C.
