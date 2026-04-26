# client.ts

## 概述

API 客户端模块，封装所有后端接口调用。作为前端的 HTTP 抽象层，提供类型安全的请求函数和数据接口定义。

## 实现功能

- Axios 实例：baseURL 指向 `http://localhost:8000/api`
- 类型定义：`DocumentInfo`、`RecognitionResult`、`ConversionResult` 接口
- 文档管理 API：upload、list、get、delete、download
- 编辑 API：loadContent、saveContent
- 转换 API：convertDocument
- 识别 API：recognizePdf

## 接口定义

### DocumentInfo

| 字段 | 类型 | 说明 |
|------|------|------|
| id | string | 文档唯一标识 |
| filename | string | 文件名 |
| file_type | string | 文件类型（xlsx/docx/pdf） |
| storage_path | string | 存储路径 |
| created_at | string | 创建时间 |
| updated_at | string | 更新时间 |

### ConversionResult

| 字段 | 类型 | 说明 |
|------|------|------|
| task_id | string | 任务 ID |
| status | string | 转换状态 |
| image_paths | string[] | JPEG 路径列表 |
| error_message | string \| null | 错误信息 |

### RecognitionResult

| 字段 | 类型 | 说明 |
|------|------|------|
| id | string | 结果 ID |
| document_id | string | 文档 ID |
| contract_numbers | string[] | 合同号列表 |
| customs_numbers | string[] | 报关单号列表 |
| error_message | string \| null | 错误信息 |

## API 函数一览

| 函数 | 方法 | 端点 | 返回类型 |
|------|------|------|----------|
| uploadDocument | POST | /documents/upload | DocumentInfo |
| listDocuments | GET | /documents | DocumentInfo[] |
| getDocument | GET | /documents/:id | DocumentInfo |
| deleteDocument | DELETE | /documents/:id | void |
| getDownloadUrl | — | /documents/:id/download | string（拼接 URL） |
| loadContent | GET | /documents/:id/content | any |
| saveContent | PUT | /documents/:id/content | void |
| convertDocument | POST | /conversions | ConversionResult |
| recognizePdf | POST | /recognitions | RecognitionResult |

## 依赖

- `axios`：HTTP 请求库

## 注意事项

- baseURL 硬编码为 `localhost:8000`，部署时需通过环境变量配置
- `getDownloadUrl` 返回拼接的 URL 字符串而非调 API——实际下载由浏览器直接访问
- `loadContent` 返回类型为 `any`——可根据 file_type 细化类型
- `saveContent` 的 content 参数为 `any`，调用方需保证结构与后端约定一致
- 未配置请求拦截器和错误统一处理——各页面自行 try/catch
