# ocr_recognizer.py

## 概述

OCR 文字识别器模块，使用 PaddleOCR 对扫描件/图片型 PDF 执行中文 OCR 识别。作为基础设施层的 OCR 适配器。

## 实现功能

- 懒加载 OCR 引擎：`_get_ocr()` 延迟初始化 PaddleOCR，避免未使用时加载模型
- 逐页 OCR：将 PDF 每页渲染为 200 DPI PNG 图片，送 PaddleOCR 识别
- 文本拼接：各页识别结果以 `\n` 分隔，页内以空格拼接行文本
- 降级处理：PaddleOCR 未安装时返回空字符串（而非抛异常）

## 输入

### recognize 方法

| 参数 | 类型 | 说明 |
|------|------|------|
| pdf_data | bytes | PDF 文件二进制数据 |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| recognize | str | OCR 识别后的全部文本 |
| _get_ocr | PaddleOCR \| None | OCR 引擎实例或降级标记 |

## 依赖

- `paddleocr.PaddleOCR`：中文 OCR 引擎
- `fitz`（PyMuPDF）：PDF 页面渲染为图片

## 注意事项

- 首次运行 PaddleOCR 会自动下载模型文件（约 200MB），需确保网络和磁盘空间
- `_get_ocr` 中 `self._ocr = False` 用于区分"未初始化"和"不可用"——避免重复 ImportError
- 页面渲染 DPI 为 200（低于 jpeg_renderer 的 300），以平衡识别准确率和性能
- `cls=True` 启用文字方向分类，适合含旋转文字的扫描件
- OCR 结果通过 `line[1][0]` 提取文字（PaddleOCR 返回格式：`[[[bbox, (text, confidence)], ...], ...]`）
