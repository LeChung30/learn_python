# Giáo trình Python nhập môn

Bộ tài liệu gồm 18 buổi dành cho học sinh THPT: 10 buổi nhập môn và 8 buổi nâng cao về cấu trúc dữ liệu, giải thuật và tư duy giải bài toán. Tên thư mục, tên tệp, biến và hàm được đặt bằng tiếng Anh theo quy ước lập trình; phần giải thích, lời giảng và hướng dẫn dành cho học sinh được viết bằng tiếng Việt có dấu.

## Cấu trúc dự án

```text
session_01/
  instructor_guide.py
  lesson.ipynb
...
session_10/
  instructor_guide.py
  lesson.ipynb
...
session_18/
  instructor_guide.py
  lesson.ipynb
final_review.ipynb
algorithms_review.ipynb
build_notebooks.py
README.md
```

Mỗi thư mục `session_XX` chứa đúng hai tài liệu:

- `instructor_guide.py`: kịch bản cho giáo viên, có chú thích về mục tiêu, cách dẫn dắt, ví dụ và hoạt động trên lớp.
- `lesson.ipynb`: bài học dạng notebook, có phần trình bày bằng tiếng Việt và các ô mã Python để chạy, thử nghiệm.

`final_review.ipynb` tổng hợp kiến thức Python cơ bản. `algorithms_review.ipynb` tổng hợp cấu trúc dữ liệu và giải thuật.

Nếu cần tạo lại notebook bài học sau khi chỉnh sửa kịch bản, chạy `py -3.11 build_notebooks.py` từ thư mục gốc. Tệp tạo notebook đọc kịch bản dưới dạng UTF-8 và ghi notebook bằng UTF-8, không chuyển tiếng Việt qua mã hóa bảng điều khiển.

## Cách sử dụng

1. Dạy `session_01` đến `session_10` theo thứ tự. Chỉ chuyển sang `session_11`–`session_18` khi học sinh đã thực hành tốt hàm, list, dictionary và vòng lặp.
2. Giáo viên dùng `instructor_guide.py` để chuẩn bị nội dung và hoạt động.
3. Mở `lesson.ipynb` bằng Jupyter hoặc VS Code để trình bày bài học. Cho học sinh dự đoán kết quả trước khi chạy từng ô mã.
4. Cuối phần nhập môn, dùng `final_review.ipynb`; cuối phần nâng cao, dùng `algorithms_review.ipynb`.

## Thời lượng và lộ trình nâng cao

Khuyến nghị **8 buổi bổ sung, mỗi buổi 90 phút** (tổng cộng khoảng 12 giờ học có hướng dẫn). Thời lượng này phù hợp với một giáo viên và học sinh đã hoàn thành khóa nhập môn: mỗi chủ đề có phần giải thích, mô phỏng bằng tay, thực hành có hướng dẫn và bài tập. Nếu học sinh chưa vững Python, nên dành thêm 1–2 buổi củng cố trước khi bắt đầu; nếu cần nhiều thời gian tự giải bài, có thể kéo dài mỗi buổi lên 120 phút.

| Buổi | Nội dung nâng cao |
|---|---|
| 11 | Phân rã bài toán và độ phức tạp Big O |
| 12 | Mảng, tổng tiền tố và kỹ thuật hai con trỏ |
| 13 | Stack, queue và ứng dụng |
| 14 | Set, dictionary, bảng băm và đếm tần suất |
| 15 | Sắp xếp và tìm kiếm nhị phân |
| 16 | Đệ quy và quay lui |
| 17 | Đồ thị, BFS và DFS |
| 18 | Quy hoạch động nhập môn và dự án tổng kết |

## Phương pháp học đề xuất

- Học lần lượt; không cần có kiến thức lập trình trước.
- Tự gõ lại ví dụ, thay đổi dữ liệu và quan sát kết quả.
- Trước khi viết mã, trình bày các bước giải bằng lời.
- Khi gặp lỗi, đọc thông báo, xác định dòng có vấn đề và thử kiểm tra từng bước nhỏ.
- Tự kiểm thử cả dữ liệu thông thường, giá trị biên và trường hợp danh sách rỗng.
- Có thể dùng Python 3.10 trở lên. Giáo trình chỉ sử dụng thư viện chuẩn, không cần cài thêm gói.

## Lộ trình

| Buổi | Nội dung |
|---|---|
| 1 | Làm quen Python: chương trình, biến, kiểu dữ liệu, toán tử, điều kiện và vòng lặp |
| 2 | Biểu thức điều kiện và rẽ nhánh |
| 3 | Vòng lặp, đếm và tính tổng |
| 4 | Chuỗi và danh sách |
| 5 | Dictionary và dữ liệu có cấu trúc |
| 6 | Hàm, giá trị trả về và kiểm thử |
| 7 | Thuật toán tìm kiếm, sắp xếp và hiệu quả |
| 8 | Đọc/ghi tệp và xử lý dữ liệu không hợp lệ |
| 9 | Dự án trò chơi hỏi đáp |
| 10 | Dự án tổng kết quản lý điểm học sinh |
| 11 | Phân rã bài toán và độ phức tạp Big O |
| 12 | Mảng, tổng tiền tố và hai con trỏ |
| 13 | Stack và queue |
| 14 | Set, dictionary và bảng băm |
| 15 | Sắp xếp và tìm kiếm nhị phân |
| 16 | Đệ quy và quay lui |
| 17 | Đồ thị, BFS và DFS |
| 18 | Quy hoạch động nhập môn và dự án tổng kết |
