# conversion_service.py

## 概述

文档转换应用服务，负责编排 Excel/Word 文件转换为 JPEG 图片的完整流程。作为 DDD 应用层组件，协调领域实体、基础设施适配器和文件存储之间的交互。

## 实现功能

- 接收文档 ID，启动异步转换任务
- 通过 DocumentService 查询文档元信息
- 从 MinIO 下载原始文件
- 调用 LibreOffice headless 将 xlsx/docx 转为 PDF
- 调用 pdf2image 将 PDF 渲染为 300 DPI JPEG 图片
- 将生成的 JPEG 上传回 MinIO
- 管理转换任务状态（PENDING → PROCESSING → COMPLETED / FAILED）
- 异常时自动标记任务失败并记录错误信息

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| document_service | DocumentService | 文档查询服务 |
| storage | MinioStorage | MinIO 文件存取适配器 |
| libreoffice | LibreOfficeConverter | LibreOffice 转换器（xlsx/docx → PDF） |
| renderer | JpegRenderer | PDF 渲染器（PDF → JPEG） |
| document_id | str | 要转换的文档 ID |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| ConversionTask | ConversionTask | 转换任务实体，包含任务 ID、状态和生成的 JPEG 路径列表 |

## 依赖

- `src.application.document_service.DocumentService`：文档查询
- `src.domain.conversion.entities.ConversionTask`：转换任务实体与状态机
- `src.domain.shared.value_objects.DocumentId`：文档 ID 值对象
- `src.infrastructure.converters.libreoffice_converter.LibreOfficeConverter`：LibreOffice PDF 转换
- `src.infrastructure.converters.jpeg_renderer.JpegRenderer`：PDF 到 JPEG 渲染
- `src.infrastructure.file_storage.minio_adapter.MinioStorage`：对象存储适配器

## 注意事项

- 转换流程是同步执行的（在当前版本中），大文件可能导致请求超时，后续应接入 Celery 异步任务队列
- JPEG 输出路径格式为 `{storage_path}/jpeg/page_{i+1}.jpg`
- 文档不存在时会返回 FAILED 状态的 ConversionTask，而非抛出异常
- LibreOffice 需要在运行环境中预装（`libreoffice-headless` 包）
- pdf2image 依赖 poppler 工具库
