from __future__ import annotations

import importlib.util
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "clean-zh-spacing" / "scripts" / "clean_zh_spacing.py"
spec = importlib.util.spec_from_file_location("clean_zh_spacing", SCRIPT)
module = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(module)


CASES = {
    "中文 AI 文案": "中文AI文案",
    "中文\u3000AI\u00a0示例": "中文AI示例",
    "中文 文案": "中文文案",
    "中文　，　示例": "中文，示例",
    "中文 （ 示例 ）": "中文（示例）",
    "中文 ( 示例 )": "中文(示例)",
    "中文 & English": "中文&English",
    "English & 中文": "English&中文",
    "A & B": "A & B",
    "Product　　Name": "Product Name",
    "Agent   Framework": "Agent Framework",
    "Hello ,  world": "Hello, world",
    "Hello,world!Next": "Hello, world! Next",
    "key:value": "key: value",
    "12 : 30": "12:30",
    "版本 2 . 0 发布": "版本2.0发布",
    "新增 200 + 项能力": "新增200+项能力",
    "50 % 完成": "50%完成",
    "https://example.com/v1.2": "https://example.com/v1.2",
    "3.14": "3.14",
    "A + B": "A + B",
}


for source, expected in CASES.items():
    actual = module.clean_text(source)
    assert actual == expected, f"{source!r}: expected {expected!r}, got {actual!r}"

assert module.clean_text("Hello,world", fill_ascii_punctuation=False) == "Hello,world"

print(f"{len(CASES) + 1} spacing cases passed")
