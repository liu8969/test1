# editing.py

## 概述

文档编辑 REST API 路由模块，提供文档内容的加载和保存接口。作为 DDD 接口层的 API 适配器，将前端编辑器的 HTTP 请求转换为 EditingService 调用。

## 实现功能

- 加载内容：`GET /api/documents/{document_id}/content` —— 将文件转为前端可编辑格式
- 保存内容：`PUT /api/documents/{document_id}/content` —— 将前端编辑内容写回文件
- 文档存在性校验：返回 404 若文档不存在
- 异常映射：`ValueError`（不支持的文件类型）→ 400

## 输入

### GET /api/documents/{document_id}/content

| 参数 | 来源 | 类型 | 说明 |
|------|------|------|------|
| document_id | 路径 | str | 文档 ID |

### PUT /api/documents/{document_id}/content

| 参数 | 来源 | 类型 | 说明 |
|------|------|------|------|
| document_id | 路径 | str | 文档 ID |
| content | 请求体 | dict | 编辑内容（xlsx 含 cells，docx 含 delta） |

## 输出

| 端点 | 响应格式 |
|------|----------|
| GET load | `{"document_id": "...", "file_type": "xlsx", "cells": [...]}` 或 `{"file_type": "docx", "delta": {...}}` |
| PUT save | `{"status": "saved"}` |

## 依赖

- `src.application.document_service.DocumentService`：文档查询
- `src.application.editing_service.EditingService`：编辑服务
- `src.interfaces.api.dependencies.{get_document_service, get_editing_service}`：DI 工厂函数

## 注意事项

- editing 路由与 documents 路由共享 `/api/documents` 前缀（在 `main.py` 中注册）
- `load_content` 先通过 doc_service 检查文档存在性，再调用 editing_service 加载内容——两次查询同一文档
- `FileNotFoundError`（MinIO 中无文件）与文档记录不存在的错误区分开，均返回 404
- `save_content` 中的 `content` 参数未使用 Pydantic 模型校验，直接接收原始 dict
