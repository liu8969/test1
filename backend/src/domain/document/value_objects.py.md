# value_objects.py

## 概述

文档聚合的值对象模块，定义文件类型枚举。用于约束和标识文档支持的文件格式。

## 实现功能

- 文件类型枚举：约束文档只能为 XLSX、DOCX、PDF 三种格式
- 兼具 str 特性：继承 `str` 和 `Enum`，可与字符串直接比较和序列化

## 输入

无构造参数——作为枚举值直接引用，如 `FileType.XLSX`、`FileType.DOCX`、`FileType.PDF`。

## 输出

| 枚举值 | 原始值 | 说明 |
|--------|--------|------|
| FileType.XLSX | `"xlsx"` | Excel 电子表格 |
| FileType.DOCX | `"docx"` | Word 文档 |
| FileType.PDF | `"pdf"` | PDF 文档 |

## 依赖

- `enum`（标准库）：`Enum` 基类

## 注意事项

- 继承 `str` 使其可在 API 响应中直接序列化为字符串，也方便与字符串字面量比较
- 新增文件类型时需同步在 API 层文件类型校验处添加白名单
