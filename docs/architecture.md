# DocPlatform 架构总览

## 项目概述

DocPlatform 是一个前后端分离的在线文档处理平台。后端采用 Python DDD（领域驱动设计）分层架构，前端使用 React + TypeScript。

### 核心功能

| 功能 | 说明 |
|------|------|
| 在线编辑 Excel | 表格单元格编辑，openpyxl ↔ JSON 双向转换 |
| 在线编辑 Word | 富文本编辑，python-docx ↔ Quill Delta 双向转换 |
| 文档转 JPEG | LibreOffice → PDF → pdf2image 300 DPI 高保真渲染 |
| PDF 号码识别 | 文字型 PDF（PyMuPDF）或扫描件（PaddleOCR）→ 正则提取合同号/报关单号 |

---

## 系统架构图

```
┌────────────────────────────────────────────────────┐
│                    前端 (React)                     │
│   HomePage  EditorPage  ConvertPage  RecognizePage  │
│         │         │           │            │        │
│         └─────────┴───────────┴────────────┘        │
│                         │                           │
│                   axios /api/*                       │
└─────────────────────────┬───────────────────────────┘
                          │ HTTP
┌─────────────────────────┴───────────────────────────┐
│                 FastAPI (interfaces/)                │
│  documents  editing  conversions  recognitions        │
│         │        │          │            │           │
│         └────────┴──────────┴────────────┘           │
│                         │                           │
│  ┌──────────────────────┴──────────────────────┐    │
│  │           Application Layer                  │    │
│  │  DocumentService  EditingService             │    │
│  │  ConversionService  RecognitionService       │    │
│  └──────────────────────┬──────────────────────┘    │
│                         │                           │
│  ┌──────────────────────┴──────────────────────┐    │
│  │             Domain Layer                     │    │
│  │  Document  ConversionTask  RecognitionResult │    │
│  │  ValueObjects  Repository(接口)              │    │
│  └──────────────────────┬──────────────────────┘    │
│                         │                           │
│  ┌──────────────────────┴──────────────────────┐    │
│  │          Infrastructure Layer                │    │
│  │  SQLAlchemy  MinIO  LibreOffice  PyMuPDF    │    │
│  │  PaddleOCR  openpyxl  python-docx           │    │
│  └──────────────────────┬──────────────────────┘    │
│                         │                           │
└─────────────────────────┼───────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          │               │               │
     ┌────┴────┐    ┌─────┴─────┐   ┌────┴────┐
     │PostgreSQL│    │  MinIO   │   │  Redis   │
     │   :5432  │    │  :9000   │   │  :6379   │
     └─────────┘    └───────────┘   └─────────┘
```

---

## DDD 分层设计

### 层级依赖规则

```
interfaces ──→ application ──→ domain
     │              │
     └──────────────┴──→ infrastructure
```

- **Domain 层**：零外部依赖，纯 Python，定义业务规则
- **Application 层**：编排用例，依赖 Domain + Infrastructure 接口
- **Infrastructure 层**：实现 Domain 定义的接口，对接外部技术
- **Interfaces 层**：HTTP 路由、请求/响应模型，对接 Application

### 各层职责

| 层 | 目录 | 包含 | 禁止 |
|----|------|------|------|
| Domain | `domain/` | 实体、值对象、聚合根、Repository 接口、领域事件 | 数据库调用、HTTP 请求、文件 I/O |
| Application | `application/` | Service（用例编排）、DTO | 直接操作数据库，绕过 Repository |
| Infrastructure | `infrastructure/` | Repository 实现、文件存储、外部服务适配器 | 包含业务规则 |
| Interfaces | `interfaces/` | FastAPI 路由、Pydantic Schema、中间件 | 包含业务逻辑 |

---

## 聚合设计

### Document 聚合（文档管理）

```
Document (聚合根)
  ├── DocumentId (值对象)
  ├── FileType (枚举: XLSX | DOCX | PDF)
  ├── filename
  └── storage_path

DocumentRepository (接口)
  ├── add(Document) → Document
  ├── get_by_id(DocumentId) → Document?
  ├── list_all() → Document[]
  └── delete(DocumentId)
```

### Conversion 聚合（格式转换）

```
ConversionTask (实体)
  ├── document_id → DocumentId
  ├── status: PENDING → PROCESSING → COMPLETED | FAILED
  └── image_paths: string[]
```

### Recognition 聚合（号码识别）

```
RecognitionResult (实体)
  ├── document_id → DocumentId
  ├── contract_numbers: string[]    # [A-Z]{2}\d{8}-\d{2}
  └── customs_numbers: string[]     # \d{18}

ContractNumber (值对象，带格式校验)
CustomsDeclarationNumber (值对象，带格式校验)
```

---

## 数据流

### 文档编辑流程

```
浏览器                   后端                       MinIO
  │                       │                          │
  │──GET /{id}/content──→│                          │
  │                       │──download(storage_path)─→│
  │                       │←────── file bytes ───────│
  │                       │ openpyxl/python-docx 解析 │
  │←── JSON(cells/delta)──│                          │
  │                       │                          │
  │    (用户在浏览器编辑)   │                          │
  │                       │                          │
  │──PUT /{id}/content──→│                          │
  │                       │ JSON → openpyxl/docx     │
  │                       │──upload(storage_path)───→│
  │←── {"status":"saved"} │                          │
```

### 转换流程

```
API → ConversionService
         │
         ├── storage.download()   ← MinIO
         ├── LibreOffice → PDF
         ├── pdf2image → JPEG[] (300 DPI)
         └── storage.upload()     → MinIO (每页一个 jpg)
```

### 识别流程

```
API → RecognitionService
         │
         ├── storage.download()   ← MinIO (PDF)
         ├── PyMuPDF 提取文本
         ├── 文字 > 50 字符？
         │   ├── 是 → 直接正则匹配
         │   └── 否 → PaddleOCR → 正则匹配
         └── 返回 {contract_numbers[], customs_numbers[]}
```

---

## 技术选型理由

| 技术 | 选择理由 |
|------|----------|
| FastAPI | 原生异步、自动 OpenAPI 文档、内置 DI |
| SQLAlchemy 2.0 | 成熟 ORM、原生 async 支持、声明式映射 |
| dependency-injector | 轻量 DI 容器，支持 DDD 分层 |
| MinIO | S3 兼容，本地部署零成本，生产可切换 S3 |
| LibreOffice | 免费、支持全格式 Office 文档转 PDF |
| pdf2image + poppler | 高质量 PDF 渲染为图片，300 DPI 保真 |
| PyMuPDF | 最快的 PDF 文本提取库，C 底层 |
| PaddleOCR | 中文 OCR 准确率最高，离线可用 |
| Luckysheet / Quill.js | 开源在线编辑方案，API 成熟 |

---

## 目录结构

```
test1/
├── docker-compose.yml          # PostgreSQL + Redis + MinIO
├── CONTRIBUTING.md             # 团队协作规范
├── docs/
│   ├── api-reference.md        # API 接口文档
│   ├── architecture.md         # 本文档
│   └── git-skill-guide.md      # Skill 使用说明
├── backend/
│   ├── pyproject.toml
│   └── src/
│       ├── config.py
│       ├── domain/
│       │   ├── document/       #   entities, value_objects, repository(接口)
│       │   ├── conversion/     #   ConversionTask, ConversionStatus
│       │   ├── recognition/    #   RecognitionResult, ContractNumber
│       │   └── shared/         #   DocumentId
│       ├── application/
│       │   ├── document_service.py
│       │   ├── editing_service.py
│       │   ├── conversion_service.py
│       │   └── recognition_service.py
│       ├── infrastructure/
│       │   ├── persistence/    #   models, repositories(实现), database, uow
│       │   ├── file_storage/   #   minio_adapter
│       │   ├── converters/     #   excel_handler, word_handler, libreoffice, jpeg_renderer
│       │   └── recognizers/    #   text_extractor, ocr_recognizer, number_extractor
│       └── interfaces/
│           ├── main.py         #   FastAPI app 入口
│           ├── api/
│           │   ├── dependencies.py
│           │   └── routes/     #   health, documents, editing, conversions, recognitions
│           └── schemas/
└── frontend/
    ├── package.json
    ├── vite.config.ts
    └── src/
        ├── App.tsx
        ├── main.tsx
        ├── api/client.ts       # axios 封装
        └── pages/
            ├── HomePage.tsx    # 文档管理
            ├── EditorPage.tsx  # 在线编辑
            ├── ConvertPage.tsx # 格式转换
            └── RecognizePage.tsx # 号码识别
```
