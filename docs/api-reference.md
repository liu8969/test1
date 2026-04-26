# DocPlatform API 接口文档

## 基础信息

- Base URL: `http://localhost:8000/api`
- Content-Type: `application/json`（文件上传使用 `multipart/form-data`）
- 跨域：允许 `localhost:5173`

---

## 1. 健康检查

### GET /api/health

系统健康检查。

**响应**：
```json
{
  "status": "ok"
}
```

---

## 2. 文档管理

### 2.1 上传文档

```
POST /api/documents/upload
Content-Type: multipart/form-data
```

**参数**：
| 参数 | 类型 | 说明 |
|------|------|------|
| file | File | 文件，支持 .xlsx / .docx / .pdf |

**响应** (200)：
```json
{
  "id": "uuid",
  "filename": "合同模板.xlsx",
  "file_type": "xlsx",
  "storage_path": "uuid/合同模板.xlsx",
  "created_at": "2026-04-26T12:00:00",
  "updated_at": "2026-04-26T12:00:00"
}
```

**错误** (400)：
```json
{
  "detail": "不支持的文件类型: image/png。仅支持 xlsx, docx, pdf"
}
```

---

### 2.2 文档列表

```
GET /api/documents
```

**响应** (200)：
```json
{
  "documents": [
    {
      "id": "uuid-1",
      "filename": "合同模板.xlsx",
      "file_type": "xlsx",
      "storage_path": "uuid-1/合同模板.xlsx",
      "created_at": "2026-04-26T12:00:00",
      "updated_at": "2026-04-26T12:00:00"
    },
    {
      "id": "uuid-2",
      "filename": "报告.docx",
      "file_type": "docx",
      "storage_path": "uuid-2/报告.docx",
      "created_at": "2026-04-26T12:00:00",
      "updated_at": "2026-04-26T12:00:00"
    }
  ]
}
```

---

### 2.3 文档详情

```
GET /api/documents/{document_id}
```

**响应** (200)：
```json
{
  "id": "uuid",
  "filename": "合同模板.xlsx",
  "file_type": "xlsx",
  "storage_path": "uuid/合同模板.xlsx",
  "created_at": "2026-04-26T12:00:00",
  "updated_at": "2026-04-26T12:00:00"
}
```

**错误** (404)：文档不存在

---

### 2.4 下载文档

```
GET /api/documents/{document_id}/download
```

**响应** (200)：文件二进制流，Content-Type 根据文件类型自动设置。

| 文件类型 | Content-Type |
|----------|--------------|
| xlsx | `application/vnd.openxmlformats-officedocument.spreadsheetml.sheet` |
| docx | `application/vnd.openxmlformats-officedocument.wordprocessingml.document` |
| pdf | `application/pdf` |

---

### 2.5 删除文档

```
DELETE /api/documents/{document_id}
```

**响应** (200)：
```json
{
  "status": "deleted"
}
```

---

## 3. 在线编辑

### 3.1 加载编辑内容

```
GET /api/documents/{document_id}/content
```

根据文件类型返回不同格式的可编辑内容。

**Excel 响应**：
```json
{
  "document_id": "uuid",
  "file_type": "xlsx",
  "cells": [
    [
      {"v": "合同编号", "m": "合同编号"},
      {"v": "金额", "m": "金额"},
      null
    ],
    [
      {"v": "LZ20260409-01", "m": "LZ20260409-01"},
      {"v": 50000, "m": "50000"},
      null
    ]
  ]
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| cells | array[][] | 二维数组，每格 `{v: 原始值, m: 显示值}`，空单元格为 null |

**Word 响应**：
```json
{
  "document_id": "uuid",
  "file_type": "docx",
  "delta": {
    "ops": [
      {"insert": "合同条款\n"},
      {"insert": "甲方：xxx公司", "attributes": {"bold": true}},
      {"insert": "\n"}
    ]
  }
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| delta.ops | array | Quill Delta 操作数组，`insert` 为文本，`\n` 为段落分隔，`attributes` 含格式 |

---

### 3.2 保存编辑内容

```
PUT /api/documents/{document_id}/content
Content-Type: application/json
```

**Excel 请求体**：
```json
{
  "cells": [
    [{"v": "新合同编号", "m": "新合同编号"}, {"v": 100000, "m": "100000"}]
  ]
}
```

**Word 请求体**：
```json
{
  "delta": {
    "ops": [
      {"insert": "修改后的文本\n"}
    ]
  }
}
```

**响应** (200)：
```json
{
  "status": "saved"
}
```

**错误** (400)：不支持编辑此文件类型

---

## 4. 格式转换

### 4.1 发起转换

```
POST /api/conversions?document_id={document_id}
```

将 Excel/Word 文档转换为 JPEG 图片。同步返回结果。

**流程**：LibreOffice headless → PDF → pdf2image (300 DPI) → JPEG → MinIO

**响应** (200)：
```json
{
  "task_id": "uuid",
  "status": "completed",
  "image_paths": [
    "uuid/合同模板.xlsx/jpeg/page_1.jpg",
    "uuid/合同模板.xlsx/jpeg/page_2.jpg"
  ],
  "error_message": null
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| task_id | string | 转换任务 ID |
| status | string | pending / processing / completed / failed |
| image_paths | string[] | 生成的 JPEG 文件在 MinIO 中的路径列表 |
| error_message | string\|null | 失败时的错误信息 |

**错误** (404)：文档不存在

**获取图片 URL**：`http://localhost:9000/documents/{image_path}`

---

## 5. PDF 号码识别

### 5.1 发起识别

```
POST /api/recognitions?document_id={document_id}
```

识别 PDF 中的合同号和报关单号。仅支持 PDF 文件。

**识别流程**：
1. PyMuPDF 提取文本 → 判断文字量
2. 文字充足（>50 字符）→ 直接正则匹配
3. 文字不足（扫描件）→ PaddleOCR 识别 → 正则匹配

**正则规则**：
- 合同号：`[A-Z]{2}\d{8}-\d{2}`（如 `LZ20260409-01`）
- 报关单号：`\d{18}`（18 位纯数字）

**响应** (200)：
```json
{
  "id": "uuid",
  "document_id": "uuid",
  "contract_numbers": ["LZ20260409-01"],
  "customs_numbers": ["514120261000122000"],
  "error_message": null
}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| contract_numbers | string[] | 识别到的合同号列表（去重） |
| customs_numbers | string[] | 识别到的报关单号列表（去重） |
| error_message | string\|null | 失败信息 |

**错误** (400)：仅支持 PDF 文件
**错误** (404)：文档不存在

---

## 错误码汇总

| 状态码 | 含义 |
|--------|------|
| 200 | 成功 |
| 400 | 请求参数错误（不支持的文件类型、不支持的操作） |
| 404 | 文档不存在 |
| 422 | 请求体格式验证失败 |

---

## 文件类型枚举

| 值 | 含义 | 支持编辑 | 支持转换 | 支持识别 |
|----|------|----------|----------|----------|
| xlsx | Excel 表格 | 是 | 是 | 否 |
| docx | Word 文档 | 是 | 是 | 否 |
| pdf | PDF 文档 | 否 | 否 | 是 |
