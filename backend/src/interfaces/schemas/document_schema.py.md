# document_schema.py

## 概述

文档相关的 Pydantic 响应模型模块，定义 API 响应的数据结构和序列化格式。

## 实现功能

- 单个文档响应：`DocumentResponse` 包含文档的全部字段
- 文档列表响应：`DocumentListResponse` 包装文档数组

## 输入

### DocumentResponse

| 字段 | 类型 | 说明 |
|------|------|------|
| id | str | 文档唯一标识 |
| filename | str | 文件名 |
| file_type | str | 文件类型（xlsx/docx/pdf） |
| storage_path | str | MinIO 存储路径 |
| created_at | str | 创建时间 |
| updated_at | str | 最后更新时间 |

### DocumentListResponse

| 字段 | 类型 | 说明 |
|------|------|------|
| documents | list[DocumentResponse] | 文档列表 |

## 输出

作为 FastAPI `response_model` 使用，自动完成：
- 序列化：将 Python 对象转为 JSON
- 字段过滤：只输出模型中声明的字段
- 类型校验：确保响应数据结构符合声明

## 依赖

- `pydantic.BaseModel`

## 注意事项

- 时间字段声明为 `str` 而非 `datetime`，需应用层在构造 DTO 时将 datetime 转为 ISO 字符串
- `class Config: from_attributes = True` 未配置——若后续从 ORM 模型直接构造，需添加此项
- 与 `DocumentDTO`（应用层）解耦：DTO 用于内部传递，Schema 用于 API 序列化
