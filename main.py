"""將隨附的吐司食譜原樣輸出至指定目錄。"""

import os
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "line.txt"
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    entry = directory / "entry.txt"
    # 按位元組複製，保留 UTF-8 原文及最後的換行。
    entry.write_bytes(source.read_bytes())
    # 即使執行環境預設限制讀取權限，也讓評審可讀取成品。
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
