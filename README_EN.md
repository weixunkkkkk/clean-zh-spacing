# clean-zh-spacing

[简体中文](./README.md) | English

A small Codex skill for normalizing spaces and punctuation in Chinese and mixed-language copy.

## What it does

- Recognizes ASCII, full-width, non-breaking, and common Unicode horizontal spaces.
- Removes unwanted spaces around Chinese text and full-width punctuation.
- Preserves one required ASCII space inside English phrases.
- Conservatively adds a missing space after half-width English punctuation.
- Preserves compact forms such as decimals, times, URLs, version numbers, and math expressions.

## Install

Copy the `clean-zh-spacing` folder into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R clean-zh-spacing ~/.codex/skills/
```

Restart Codex or open a new task, then invoke `$clean-zh-spacing` or ask Codex to normalize Chinese spacing.

## Script usage

```bash
python3 clean-zh-spacing/scripts/clean_zh_spacing.py input.txt
python3 clean-zh-spacing/scripts/clean_zh_spacing.py --no-fill input.txt
python3 clean-zh-spacing/scripts/clean_zh_spacing.py --in-place input.txt
```

Without a file argument, the script reads from standard input. Without `--in-place`, it writes the result to standard output.

## Example

```text
Input:  中文　AI 文案　，Product　　Name works;Hello,world!
Output: 中文AI文案，Product Name works; Hello, world!
```

## Privacy

This repository contains only generic examples and executable rules. It does not include local paths, personal data, private reference material, or generated caches.
