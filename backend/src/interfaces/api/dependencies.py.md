# dependencies.py

## 概述

依赖注入模块，创建并管理所有应用服务的模块级单例，通过 FastAPI `Depends` 机制注入到路由处理函数中。

## 实现功能

- 基础设施组件初始化：UnitOfWork、MinioStorage、LibreOfficeConverter、JpegRenderer 等
- 四个应用服务的单例创建：DocumentService、EditingService、ConversionService、RecognitionService
- 四个工厂函数：`get_document_service()`、`get_editing_service()`、`get_conversion_service()`、`get_recognition_service()`
- 通过 FastAPI `Depends()` 实现路由层面的依赖注入

## 输入

无——所有组件在模块加载时以模块级变量初始化，无需外部参数。

## 输出

| 函数 | 返回类型 | 说明 |
|------|----------|------|
| get_document_service() | DocumentService | 文档管理服务 |
| get_editing_service() | EditingService | 编辑服务 |
| get_conversion_service() | ConversionService | 转换服务 |
| get_recognition_service() | RecognitionService | 识别服务 |

## 依赖

- `src.application.*`：四个应用服务
- `src.infrastructure.converters.libreoffice_converter.LibreOfficeConverter`
- `src.infrastructure.converters.jpeg_renderer.JpegRenderer`
- `src.infrastructure.file_storage.minio_adapter.MinioStorage`
- `src.infrastructure.persistence.unit_of_work.UnitOfWork`
- `src.infrastructure.recognizers.text_extractor.TextExtractor`
- `src.infrastructure.recognizers.ocr_recognizer.OcrRecognizer`
- `src.infrastructure.recognizers.number_extractor.NumberExtractor`

## 注意事项

- 当前为手动 DI（非 dependency-injector 容器），服务间依赖通过构造函数显式传递
- 所有服务在模块导入时立即创建，意味着导入此模块时数据库连接和各适配器都需要可用
- 如需支持测试，可将工厂函数改为接收覆盖参数（如 `get_document_service(override=None)`）
- MinIO 连接信息（endpoint、access_key、secret_key）当前硬编码在模块内，后续应从配置环境变量读取
