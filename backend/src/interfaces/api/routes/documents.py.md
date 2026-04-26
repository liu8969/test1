# documents.py

## 概述

文档管理 REST API 路由模块，提供文档的增删查改（上传、列表、详情、下载、删除）接口。作为 DDD 接口层的 API 适配器，将 HTTP 请求转换为应用服务调用。

## 实现功能

- 文件上传：`POST /api/documents/upload` —— 接收多部件表单文件
- 文档列表：`GET /api/documents` —— 返回所有文档
- 文档详情：`GET /api/documents/{document_id}` —— 返回单个文档元信息
- 文件下载：`GET /api/documents/{document_id}/download` —— StreamingResponse 流式返回文件
- 文档删除：`DELETE /api/documents/{document_id}` —— 删除文档及文件
- 文件类型校验：`_get_file_type()` 根据扩展名和 content_type 判定 FileType
- Content-Type 映射：根据文件类型设置对应的 MIME 类型

## 输入

| 端点 | 方法 | 参数 |
|------|------|------|
| `/api/documents/upload` | POST | file: UploadFile（multipart/form-data） |
| `/api/documents` | GET | 无 |
| `/api/documents/{document_id}` | GET | document_id: str（路径参数） |
| `/api/documents/{document_id}/download` | GET | document_id: str（路径参数） |
| `/api/documents/{document_id}` | DELETE | document_id: str（路径参数） |

## 输出

| 端点 | 响应模型 | 说明 |
|------|----------|------|
| upload | DocumentResponse | 新上传的文档信息 |
| list | DocumentListResponse | 所有文档列表 |
| get | DocumentResponse | 单个文档信息 |
| download | StreamingResponse | 文件流 + Content-Disposition 头 |
| delete | `{"message": "已删除"}` | 删除确认 |

## 依赖

- `src.application.document_service.DocumentService`：文档管理服务
- `src.interfaces.schemas.document_schema.DocumentResponse, DocumentListResponse`：Pydantic 响应模型
- `src.interfaces.api.dependencies.get_document_service`：DI 工厂函数
- `src.domain.document.value_objects.FileType`：文件类型枚举

## 注意事项

- 上传时文件名校验非空（空文件名返回 400）
- 不支持的文件类型（非 xlsx/docx/pdf）返回 400
- 下载不存在的文档返回 404
- `StreamingResponse` 使用 `io.BytesIO(data)` 包装字节数据
- 包含 MIME 类型映射表支持 xlsx/docx/pdf 的 Content-Type
