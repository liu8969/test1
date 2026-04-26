# libreoffice_converter.py

## 概述

LibreOffice 转换器模块，通过命令行调用 LibreOffice headless 将 Office 文档转为 PDF。作为基础设施层的文档转换适配器。

## 实现功能

- 可用性检测：`is_available()` 检查 libreoffice 命令是否在 PATH 中
- Office → PDF 转换：`convert_to_pdf()` 将 xlsx/docx 二进制数据转为 PDF bytes
- 临时文件管理：使用 `tempfile.TemporaryDirectory` 自动清理中间文件
- 超时保护：subprocess 调用设置 120 秒超时

## 输入

| 方法 | 参数 | 类型 | 说明 |
|------|------|------|------|
| convert_to_pdf | input_data | bytes | 输入文件二进制数据 |
| convert_to_pdf | filename | str | 原始文件名（用于确定输出名） |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| is_available() | bool | LibreOffice 是否可用 |
| convert_to_pdf() | bytes | 转换后的 PDF 二进制数据 |
| convert_to_pdf_fallback() | — | 后备方案（当前抛 RuntimeError） |

## 依赖

- `subprocess`（标准库）：调用 libreoffice 命令行
- `tempfile`（标准库）：临时目录管理
- `shutil`（标准库）：`which()` 检查命令可用性

## 注意事项

- 需要系统预装 `libreoffice-headless`：`apt install libreoffice-headless` 或 `brew install libreoffice`
- 转换通过写入临时文件再读取完成，大文件可能有 I/O 开销
- `capture_output=True` 会在异常时提供 stderr 信息
- `convert_to_pdf_fallback` 当前直接抛异常，为实现占位——后续可扩展为调用外部转换 API
- 转换质量依赖 LibreOffice 渲染引擎，复杂排版可能存在差异
