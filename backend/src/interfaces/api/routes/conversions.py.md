# conversions.py

## 概述

文档转换 REST API 路由模块，提供 Excel/Word 转 JPEG 的接口。作为 DDD 接口层的 API 适配器，接收转换请求并返回任务状态。

## 实现功能

- 发起转换：`POST /api/conversions` —— 对指定文档启动转换任务
- 文档存在性校验：文档不存在返回 404
- 任务状态返回：task_id、status、image_paths、error_message

## 输入

### POST /api/conversions

| 参数 | 来源 | 类型 | 说明 |
|------|------|------|------|
| document_id | 查询参数 | str | 要转换的文档 ID |

## 输出

```json
{
  "task_id": "uuid-string",
  "status": "pending|processing|completed|failed",
  "image_paths": ["path/to/page_1.jpg", ...],
  "error_message": null
}
```

## 依赖

- `src.application.document_service.DocumentService`：文档查询
- `src.application.conversion_service.ConversionService`：转换服务
- `src.interfaces.api.dependencies.{get_document_service, get_conversion_service}`：DI 工厂函数

## 注意事项

- 当前转换为同步执行——大文件转换时请求会阻塞，应改为后台任务 + 轮询模式
- 无独立的任务查询端点（`GET /api/conversions/{task_id}`），任务状态在 POST 响应中直接返回
- `image_paths` 返回的是 MinIO key，前端需通过预签名 URL 或其他方式获取图片
