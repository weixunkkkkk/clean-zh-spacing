---
name: clean-zh-spacing
description: Normalize full-width and half-width whitespace and punctuation spacing in Chinese copy. Use when the user says 去空格, 清理中英文空格, 删除中文和英文或数字之间的空格, 处理全角或半角空格, 调整全角或半角符号间距, or asks to normalize Chinese prose and mixed-language copy. Remove unwanted spacing around Chinese text and punctuation, preserve English phrase spacing, and conservatively fill required spaces after half-width English punctuation.
---

# Clean Zh Spacing

## Workflow

Return cleaned text directly for a short passage.
Use `scripts/clean_zh_spacing.py` for long text, files, or repeatable verification.
Review the result in context when spacing requires language judgment.

## Rules

- Recognize ASCII spaces, tabs, ideographic full-width spaces, non-breaking spaces, and common Unicode horizontal spaces.
- Collapse required spacing inside English phrases to one ASCII space: `Product　　Name` -> `Product Name`.
- Remove spaces between Chinese characters in ordinary prose: `中文 文案` -> `中文文案`.
- Remove spaces at Chinese and ASCII letter or number boundaries: `中文 AI 文案` -> `中文AI文案`.
- Remove spaces around full-width punctuation and symbols: `中文　，　示例` -> `中文，示例`.
- Remove unnecessary spaces around half-width symbols when the surrounding copy contains Chinese: `中文 ( 示例 )` -> `中文(示例)`.
- Remove spaces before half-width closing punctuation and after half-width opening brackets: `Hello , world` -> `Hello, world`.
- Add one ASCII space after half-width `, ; : ! ?` only when an English context makes the missing space unambiguous: `Hello,world` -> `Hello, world`; `key:value` -> `key: value`.
- Preserve paragraph breaks.
- Preserve correct English phrases such as `Product Name`, `System 7`, and `Agent Framework`.
- Preserve compact forms such as `3.14`, `12:30`, `https://example.com`, `v1.2`, and `A + B`.
- Do not convert full-width punctuation to half-width punctuation or vice versa.
- Do not infer missing word boundaries in ambiguous strings such as `ProductName`.
- Avoid applying the script blindly to code or preformatted text where spaces are semantic.

## Script

Run:

```bash
python3 scripts/clean_zh_spacing.py input.txt
python3 scripts/clean_zh_spacing.py --no-fill input.txt
python3 scripts/clean_zh_spacing.py --in-place input.txt
```

The script accepts stdin when no file is provided and writes cleaned text to stdout by default.
Use `--no-fill` for removal and normalization only, without adding conservative English punctuation spacing.
