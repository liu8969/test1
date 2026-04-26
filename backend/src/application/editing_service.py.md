# editing_service.py

## 概述

文档编辑应用服务，负责加载文档内容为前端可编辑格式，以及将前端编辑后的内容保存回文档。作为 DDD 应用层组件，桥接前端编辑器（Luckysheet/Quill.js）与后端文件存储。

## 实现功能

- 加载 Excel 内容：通过 ExcelHandler 将 xlsx 二进制数据转为 Luckysheet 二维数组格式
- 加载 Word 内容：通过 WordHandler 将 docx 二进制数据转为 Quill Delta JSON 格式
- 保存 Excel 编辑：将 Luckysheet 二维数组转回 xlsx 二进制并上传 MinIO
- 保存 Word 编辑：将 Quill Delta JSON 转回 docx 二进制并上传 MinIO
- 文件类型校验：仅支持 xlsx 和 docx 的编辑，其他类型会抛出异常

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| document_service | DocumentService | 文档查询服务 |
| uow | UnitOfWork | 工作单元（预留，当前未直接使用） |
| storage | MinioStorage | MinIO 文件存取适配器 |

### load_content 方法

| 参数 | 类型 | 说明 |
|------|------|------|
| document_id | str | 要加载的文档 ID |

### save_content 方法

| 参数 | 类型 | 说明 |
|------|------|------|
| document_id | str | 要保存的文档 ID |
| content | dict[str, Any] | 前端编辑内容（xlsx 时含 cells 字段，docx 时含 delta 字段） |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| load_content 返回值 | dict[str, Any] | `{"file_type": "xlsx", "cells": [...]}` 或 `{"file_type": "docx", "delta": {...}}` |
| save_content 返回值 | dict[str, str] | `{"status": "saved"}` |

## 依赖

- `src.application.document_service.DocumentService`：文档查询
- `src.domain.document.value_objects.FileType`：文件类型枚举
- `src.infrastructure.converters.excel_handler.ExcelHandler`：xlsx ↔ Luckysheet JSON
- `src.infrastructure.converters.word_handler.WordHandler`：docx ↔ Quill Delta JSON
- `src.infrastructure.file_storage.minio_adapter.MinioStorage`：对象存储适配器

## 注意事项

- 文档不存在时 `load_content` 和 `save_content` 均抛出 `FileNotFoundError`
- 不支持的文件类型调用 `save_content` 时抛出 `ValueError("不支持编辑此文件类型")`
- Excel 的 cells 为空数组时默认 `[]`，Word 的 delta 为空时默认 `{"ops": []}`
- 保存时直接覆盖 MinIO 中的原始文件（不保留历史版本）
