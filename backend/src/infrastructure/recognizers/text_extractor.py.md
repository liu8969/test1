# text_extractor.py

## 概述

PDF 文字提取器模块，使用 PyMuPDF（fitz）从文字型 PDF 中提取文本内容，并提供文字量判断方法。

## 实现功能

- 文本提取：`extract()` 逐页提取 PDF 文本，用换行符拼接
- 文字量判断：`has_sufficient_text()` 判断 PDF 是否包含足够文字（默认阈值 50 字符）
- 流式读取：通过 `fitz.open(stream=...)` 直接从内存读取 PDF

## 输入

| 方法 | 参数 | 类型 | 说明 |
|------|------|------|------|
| extract | pdf_data | bytes | PDF 文件二进制数据 |
| has_sufficient_text | pdf_data | bytes | PDF 文件二进制数据 |
| has_sufficient_text | min_chars | int | 文字量阈值（默认 50） |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| extract | str | PDF 全部文本，页间以 `\n` 分隔 |
| has_sufficient_text | bool | 文字量 >= min_chars 返回 True |

## 依赖

- `fitz`（PyMuPDF）：PDF 读取与文本提取

## 注意事项

- 文字量阈值 50 字符为经验值——正常文字型 PDF 通常包含数百字符以上
- 扫描件（纯图片 PDF）`page.get_text()` 返回空字符串，文字量不会达标
- `doc.close()` 确保 PDF 文件句柄释放，避免内存泄漏
- 不保留文本位置和字体信息——如需高亮定位需使用 `page.get_text("words")` 等 API
