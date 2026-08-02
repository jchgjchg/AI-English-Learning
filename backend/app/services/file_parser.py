import re
from pathlib import Path


def parse_filename(filename: str):
    """
    解析文件名，支持格式：

    - {book}-{lesson_number} - {title}.mp3
      e.g. "1-1 - Excuse me!.mp3"
    - {lesson_number} - {title}.mp3
      e.g. "1 - Excuse me!.mp3"  (默认 book=1)
    """
    name = Path(filename).stem
    name = name.replace("－", "-").replace("—", "-").strip()

    # 尝试匹配 book-lesson 格式: "1-1 - Excuse me!"
    match = re.match(r"^(\d+)\s*-\s*(\d+)\s*[- ]\s*(.+)$", name)
    if match:
        return {
            "book": int(match.group(1)),
            "lesson_number": int(match.group(2)),
            "title": match.group(3).strip(),
        }

    # 尝试匹配 lesson-only 格式: "1 - Excuse me!" 或 "1-Excuse me!"
    match = re.match(r"^(\d+)\s*[- ]\s*(.+)$", name)
    if match:
        return {
            "book": 1,  # 默认 Book 1
            "lesson_number": int(match.group(1)),
            "title": match.group(2).strip(),
        }

    # 回退
    return {
        "book": 1,
        "lesson_number": 0,
        "title": name,
    }
