# recognition_service.py

## 概述

PDF 号码识别应用服务，负责从 PDF 文件中提取合同号和报关单号。作为 DDD 应用层组件，编排文字提取（PyMuPDF）和 OCR 识别（PaddleOCR）双路径策略，并对提取文本执行正则匹配。

## 实现功能

- 接收 PDF 文档 ID，发起识别流程
- 通过 DocumentService 查询文档元信息并从 MinIO 下载 PDF
- 智能路由：文字型 PDF 直接 PyMuPDF 提取文本，扫描件则走 PaddleOCR 识别
- 对提取的文本执行正则匹配，分离合同号和报关单号
- 返回包含号码列表和错误信息的 RecognitionResult 实体
- 异常时返回带 error_message 的结果，而非抛出异常

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| document_service | DocumentService | 文档查询服务 |
| storage | MinioStorage | MinIO 文件存取适配器 |
| text_extractor | TextExtractor | PyMuPDF 文字提取器 |
| ocr_recognizer | OcrRecognizer | PaddleOCR 识别器（中文） |
| number_extractor | NumberExtractor | 正则号码提取器 |

### recognize 方法

| 参数 | 类型 | 说明 |
|------|------|------|
| document_id | str | PDF 文档 ID |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| RecognitionResult | RecognitionResult | 识别结果实体，含 contract_numbers、customs_numbers 和 error_message |

### 号码格式

| 类型 | 正则 | 示例 |
|------|------|------|
| 合同号 | `[A-Z]{2}\d{8}-\d{2}` | LZ20260409-01 |
| 报关单号 | `\d{18}` | 514120261000122000 |

## 依赖

- `src.application.document_service.DocumentService`：文档查询
- `src.domain.recognition.entities.RecognitionResult`：识别结果实体
- `src.domain.shared.value_objects.DocumentId`：文档 ID 值对象
- `src.infrastructure.recognizers.text_extractor.TextExtractor`：PyMuPDF 文本提取
- `src.infrastructure.recognizers.ocr_recognizer.OcrRecognizer`：PaddleOCR 识别
- `src.infrastructure.recognizers.number_extractor.NumberExtractor`：正则号码提取

## 注意事项

- 路由策略：`has_sufficient_text()` 以 50 字符为阈值判断文字型还是扫描件
- OCR 识别为空时不会抛异常，而是设置 `error_message` 并返回
- 文档不存在时同样设置 error_message 而非抛异常
- 所有异常被捕获并转为 error_message，保证接口不会因识别失败而 500
- PaddleOCR 需预装且首次运行会下载模型文件
