"""Rebuild lesson notebooks from UTF-8 instructor guides."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SESSION_TITLES = {
    1: "Nhập môn Python: biến, toán tử, điều kiện và vòng lặp",
    2: "Biểu thức điều kiện và rẽ nhánh",
    3: "Vòng lặp, đếm và tính tổng",
    4: "Chuỗi và danh sách",
    5: "Dictionary và dữ liệu có cấu trúc",
    6: "Hàm, giá trị trả về và kiểm thử",
    7: "Tìm kiếm, sắp xếp và độ phức tạp",
    8: "Đọc tệp và xử lý dữ liệu không hợp lệ",
    9: "Dự án: trò chơi hỏi đáp",
    10: "Dự án: quản lý điểm học sinh",
    11: "Phân rã bài toán và độ phức tạp Big O",
    12: "Mảng, tổng tiền tố và kỹ thuật hai con trỏ",
    13: "Stack, queue và ứng dụng",
    14: "Set, dictionary và bảng băm",
    15: "Sắp xếp và tìm kiếm nhị phân",
    16: "Đệ quy và quay lui",
    17: "Đồ thị, BFS và DFS",
    18: "Quy hoạch động nhập môn và dự án tổng kết",
}


def build_notebook(session_dir: Path) -> None:
    session_number = int(session_dir.name.removeprefix("session_"))
    title = SESSION_TITLES[session_number]
    guide_path = session_dir / "instructor_guide.py"
    lines = guide_path.read_text(encoding="utf-8").splitlines(keepends=True)
    if lines and lines[0].lstrip().startswith('"""'):
        lines = lines[1:]

    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                f"# Buổi {session_number:02d} — {title}\n",
                "\n",
                "Đọc phần giải thích, dự đoán kết quả rồi chạy lần lượt từng ô mã. "
                "Tên biến và hàm trong Python dùng tiếng Anh; phần giảng dạy "
                "được trình bày bằng tiếng Việt có dấu.\n",
            ],
        }
    ]
    markdown_lines: list[str] = []
    code_lines: list[str] = []

    def flush_markdown() -> None:
        while markdown_lines and not markdown_lines[-1].strip():
            markdown_lines.pop()
        if markdown_lines:
            cells.append(
                {
                    "cell_type": "markdown",
                    "metadata": {},
                    "source": markdown_lines.copy(),
                }
            )
            markdown_lines.clear()

    def flush_code() -> None:
        while code_lines and not code_lines[-1].strip():
            code_lines.pop()
        if code_lines:
            cells.append(
                {
                    "cell_type": "code",
                    "execution_count": None,
                    "metadata": {},
                    "outputs": [],
                    "source": code_lines.copy(),
                }
            )
            code_lines.clear()

    for line in lines:
        if line.startswith("#"):
            flush_code()
            markdown_lines.append(line[1:].lstrip().rstrip("\n") + "\n")
        elif not line.strip():
            if code_lines:
                code_lines.append(line)
            elif markdown_lines:
                markdown_lines.append("\n")
        else:
            flush_markdown()
            code_lines.append(line)

    flush_code()
    flush_markdown()
    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python", "version": "3"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    notebook_path = session_dir / "lesson.ipynb"
    notebook_path.write_text(
        json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
        newline="\n",
    )


for directory in sorted(ROOT.glob("session_[0-9][0-9]")):
    build_notebook(directory)

print("Rebuilt lesson notebooks using UTF-8 source files.")
