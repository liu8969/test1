# recognitions.py

## 概述

PDF 号码识别 REST API 路由模块，提供合同号和报关单号的识别接口。作为 DDD 接口层的 API 适配器，接收 PDF 文档 ID 并返回识别结果。

## 实现功能

- 发起识别：`POST /api/recognitions` —— 对指定 PDF 文档启动号码识别
- 文档存在性校验：文档不存在返回 404
- 文件类型校验：非 PDF 文件返回 400
- 结果返回：合同号列表、报关单号列表、错误信息

## 输入

### POST /api/recognitions

| 参数 | 来源 | 类型 | 说明 |
|------|------|------|------|
| document_id | 查询参数 | str | PDF 文档 ID |

## 输出

```json
{
  "id": "result-uuid",
  "document_id": "doc-uuid",
  "contract_numbers": ["LZ20260409-01"],
  "customs_numbers": ["514120261000122000"],
  "error_message": null
}
```

## 依赖

- `src.application.document_service.DocumentService`：文档查询
- `src.application.recognition_service.RecognitionService`：识别服务
- `src.domain.document.value_objects.FileType`：文件类型校验
- `src.interfaces.api.dependencies.{get_document_service, get_recognition_service}`：DI 工厂函数

## 注意事项

- 仅支持 PDF 文件类型，上传 xlsx/docx 的 ID 会返回 400
- 错误信息通过 `error_message` 字段返回而非 HTTP 异常——即使 OCR 失败也返回 200
- 无独立的结果查询端点（`GET /api/recognitions/{id}`），识别结果在 POST 响应中直接返回
