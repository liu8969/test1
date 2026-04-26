# word_handler.py

## 概述

Word 格式转换模块，实现 docx 二进制数据与 Quill Delta JSON 格式的双向转换。作为基础设施层的转换适配器。

## 实现功能

- docx → Quill Delta：解析段落和文本运行（run），提取粗体/斜体/下划线属性
- Quill Delta → docx：将 Delta ops 写回 Word 文档，还原文本格式
- 段落分割：以 `\n` insert 作为段落分隔符

## 输入

### to_delta

| 参数 | 类型 | 说明 |
|------|------|------|
| data | bytes | docx 文件二进制数据 |

### from_delta

| 参数 | 类型 | 说明 |
|------|------|------|
| delta | dict[str, Any] | Quill Delta JSON（含 ops 数组） |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| to_delta | dict | `{"ops": [{"insert": "文本", "attributes": {...}}, ...]}` |
| from_delta | bytes | docx 文件二进制数据 |

## 依赖

- `docx.Document`（python-docx）

## 注意事项

- 仅支持粗体（bold）、斜体（italic）、下划线（underline）三种格式属性——其他格式（字号、颜色、字体）会丢失
- 不处理图片嵌入——Word 中的图片在 Delta 中无对应表示
- 不处理表格、列表、页眉页脚等复杂文档结构
- `from_delta` 中空 ops 会产生一个空段落（`add_paragraph()` 后未添加任何内容的 run）
