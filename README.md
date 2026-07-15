# clean-zh-spacing

简体中文 | [English](./README_EN.md)

一个用于规范中文和中英混排文案中空格与标点的轻量 Codex Skill。

## 功能

- 识别半角空格、全角空格、不间断空格和常见 Unicode 横向空白。
- 删除中文与全角标点周围不需要的空格。
- 保留英文词组内部必要的一个半角空格。
- 在明确的英文语境中，为半角英文标点补充缺失的空格。
- 保护小数、时间、网址、版本号和数学表达式等紧凑格式。

## 安装

将 `clean-zh-spacing` 文件夹复制到 Codex Skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R clean-zh-spacing ~/.codex/skills/
```

重启 Codex 或新建一个任务，然后调用 `$clean-zh-spacing`，也可以直接让 Codex 清理中文文案中的空格。

## 脚本用法

```bash
python3 clean-zh-spacing/scripts/clean_zh_spacing.py input.txt
python3 clean-zh-spacing/scripts/clean_zh_spacing.py --no-fill input.txt
python3 clean-zh-spacing/scripts/clean_zh_spacing.py --in-place input.txt
```

不传入文件时，脚本会从标准输入读取文本。未使用 `--in-place` 时，结果会输出到标准输出，不修改原文件。

## 示例

```text
输入：中文　AI 文案　，Product　　Name works;Hello,world!
输出：中文AI文案，Product Name works; Hello, world!
```

## 隐私

本仓库仅包含通用示例和可执行规则，不包含本机路径、个人数据、私人参考资料或生成的缓存文件。
