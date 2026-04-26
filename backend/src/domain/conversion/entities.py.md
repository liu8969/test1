# entities.py

## 概述

转换聚合模块，定义 `ConversionTask` 实体和 `ConversionStatus` 枚举。用于跟踪 Excel/Word 文档转换为 JPEG 图片的异步任务生命周期。

## 实现功能

- 任务标识：通过 UUID 字符串唯一标识一个转换任务
- 状态机管理：`start()` → `complete()` / `fail()` 方法实现状态流转
- 结果存储：`image_paths` 列表保存转换后 JPEG 在 MinIO 中的路径
- 错误追踪：`error_message` 字段记录失败原因
- 时间追踪：`created_at` 和 `updated_at` 自动记录

### 状态机

```
PENDING ──start()──→ PROCESSING ──complete()──→ COMPLETED
                         │
                         └──fail()──→ FAILED
```

## 输入

| 参数 | 类型 | 说明 |
|------|------|------|
| id | str | 任务唯一标识（UUID4 字符串） |
| document_id | DocumentId | 关联的文档 ID |
| status | ConversionStatus | 初始状态（默认 PENDING） |
| image_paths | list[str] | JPEG 图片路径（默认空列表） |
| error_message | Optional[str] | 错误信息（默认 None） |

## 输出

| 方法 | 说明 |
|------|------|
| start() | 状态 → PROCESSING，刷新 updated_at |
| complete(image_paths) | 状态 → COMPLETED，保存图片路径 |
| fail(error) | 状态 → FAILED，保存错误信息 |

## 依赖

- `src.domain.shared.value_objects.DocumentId`：文档 ID 值对象
- `enum` / `dataclasses` / `datetime`（标准库）

## 注意事项

- 状态流转无防护逻辑——可直接从 PENDING 调用 fail()，需应用层保证合理的调用顺序
- 当前为内存实体，未持久化到数据库（后续可加入 ConversionTaskRepository）
- `image_paths` 存储的是 MinIO key，非完整 URL
