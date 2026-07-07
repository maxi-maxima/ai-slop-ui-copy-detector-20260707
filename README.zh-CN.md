# AI Slop UI Copy Detector

## 解决的痛点

AI-generated apps often ship with bland marketing and UI copy that makes products look interchangeable.

## 为什么现在值得做

Developer communities are explicitly reacting against AI slop in generated UI; copy linting is a small, shareable quality gate.

## 功能

- Flags common generic AI-marketing phrases.
- Suggests replacing vague claims with specific outcomes.
- Can fail CI with `--max-findings`.

## 安装 / 运行

无需外部依赖，Python 3.11+ 即可。

```bash
python src/ai_slop_ui_copy_detector_20260707.py --help
python src/ai_slop_ui_copy_detector_20260707.py examples/input.txt
```

## 示例

输入：

```text
Unlock your potential with our seamless experience.
Export invoices in CSV.
A cutting-edge all-in-one platform for teams.
```

输出节选：

```text
line 1: seamless experience, unlock your potential -> [specific user outcome] with our [specific user outcome].
summary: 2 generic-copy findings
```

## 自检

```bash
python tests/self_check.py
```

## 路线图

- 增加 JSON / SARIF 输出。
- 增加 GitHub Actions 示例。
- 基于真实开源仓库扩展规则。
- 发布常见平台二进制包。

## 许可证

MIT

