# entities.py

## 概述

文档聚合根模块，定义 `Document` 实体。作为 DDD 领域层的核心聚合根，代表一份上传到平台的文档。

## 实现功能

- 聚合根标识：通过 `DocumentId` 唯一标识一份文档
- 元信息管理：维护文件名、文件类型、存储路径
- 时间追踪：自动记录创建时间和最后更新时间
- 文件名更新：`update_filename()` 方法用于重命名并刷新更新时间

## 输入

| 参数 | 类型 | 说明 |
|------|------|------|
| id | DocumentId | 文档唯一标识符 |
| filename | str | 原始文件名（含扩展名） |
| file_type | FileType | 文件类型枚举 |
| storage_path | str | MinIO 存储路径 |
| created_at | datetime | 创建时间（默认当前 UTC） |
| updated_at | datetime | 最后更新时间（默认当前 UTC） |

## 输出

`Document` 是一个可变数据类（非 frozen），提供以下方法：

| 方法 | 返回值 | 说明 |
|------|--------|------|
| update_filename(new_name) | None | 更新文件名和 updated_at |

## 依赖

- `src.domain.document.value_objects.FileType`：文件类型枚举
- `src.domain.shared.value_objects.DocumentId`：文档 ID 值对象
- `dataclasses` / `datetime`（标准库）

## 注意事项

- 这是一个纯领域对象，不包含 ORM 映射——持久化在 infrastructure 层单独处理
- `created_at` 和 `updated_at` 使用 `datetime.utcnow`（非时区感知），跨时区部署时需注意
- 与 MinIO 的耦合通过 `storage_path` 字段间接关联，领域层不直接依赖文件存储
