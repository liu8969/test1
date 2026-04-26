# document_service.py

## 概述

文档管理应用服务，负责文档的增删查改（CRUD）用例编排。作为 DDD 应用层核心组件，协调领域实体、工作单元、文件存储之间的交互，是上层接口访问文档聚合的入口。

## 实现功能

- 上传文档：生成唯一 ID，将文件存入 MinIO，持久化文档元信息到数据库
- 查询文档：按 ID 检索单个文档，返回 DTO
- 列出全部文档：返回所有文档的 DTO 列表
- 下载文档：从 MinIO 读取文件内容并返回文件名与字节数据
- 删除文档：从 MinIO 移除文件并从数据库删除记录
- DTO 转换：通过 `DocumentDTO.from_entity()` 将领域实体转换为数据传输对象

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| uow | UnitOfWork | 工作单元，管理数据库事务与 Repository |
| storage | MinioStorage | MinIO 文件存取适配器 |

### upload 方法

| 参数 | 类型 | 说明 |
|------|------|------|
| filename | str | 原始文件名 |
| file_type | FileType | 文件类型枚举（XLSX/DOCX/PDF） |
| content | bytes | 文件二进制内容 |

### get / download / delete 方法

| 参数 | 类型 | 说明 |
|------|------|------|
| document_id | str | 文档唯一标识符 |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| upload 返回值 | DocumentDTO | 上传后的文档 DTO |
| get 返回值 | Optional[DocumentDTO] | 文档 DTO，不存在时返回 None |
| list_all 返回值 | list[DocumentDTO] | 所有文档 DTO 列表 |
| download 返回值 | tuple[str, bytes] | (文件名, 文件内容) |
| delete 返回值 | None | 无返回值，文档不存在时静默跳过 |

## 依赖

- `src.domain.document.entities.Document`：文档聚合根
- `src.domain.document.value_objects.FileType`：文件类型枚举
- `src.domain.shared.value_objects.DocumentId`：文档 ID 值对象
- `src.infrastructure.persistence.unit_of_work.UnitOfWork`：工作单元
- `src.infrastructure.file_storage.minio_adapter.MinioStorage`：对象存储适配器

## 注意事项

- 存储路径格式为 `{doc_id}/{filename}`，由 DocumentId 和原始文件名拼接
- `delete` 方法对不存在的文档静默跳过（不会抛异常），而 `download` 会抛出 `FileNotFoundError`
- 上传时先生成 ID 并存储文件，再持久化数据库记录——若中间步骤失败可能产生孤儿文件
