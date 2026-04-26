# repositories.py

## 概述

文档仓储实现模块，提供 `DocumentRepository` 接口的 SQLAlchemy 异步实现。作为基础设施层的持久化适配器，负责领域实体与 ORM 模型之间的双向转换。

## 实现功能

- 新增文档：将 `Document` 实体转为 `DocumentModel` 并插入数据库
- 按 ID 查询：通过主键检索文档，ORM 模型 → 领域实体
- 列出全部：查询所有文档并转为实体列表
- 删除文档：按主键删除（存在则删除，不存在静默跳过）
- 实体转换：`_to_entity()` 将 ORM 模型转为领域实体

## 输入

| 方法 | 参数 | 类型 | 说明 |
|------|------|------|------|
| __init__ | session | AsyncSession | 数据库异步会话 |
| add | document | Document | 领域实体 |
| get_by_id | document_id | DocumentId | 文档 ID 值对象 |
| list_all | 无 | — | — |
| delete | document_id | DocumentId | 文档 ID 值对象 |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| add | Document | 持久化后的实体 |
| get_by_id | Optional[Document] | 领域实体或 None |
| list_all | list[Document] | 领域实体列表 |
| delete | None | 无返回值 |
| _to_entity | Document | ORM 模型 → 领域实体 |

## 依赖

- `sqlalchemy.select` / `sqlalchemy.ext.asyncio.AsyncSession`
- `src.domain.document.entities.Document`：领域实体
- `src.domain.document.repository.DocumentRepository`：仓储抽象接口
- `src.infrastructure.persistence.models.DocumentModel`：ORM 模型

## 注意事项

- `add` 使用 `self._session.add(model)` 而非 `await self._session.flush()`，事务提交在 Unit of Work 的 `__aexit__` 或 `commit()` 时统一执行
- `get_by_id` 通过 `scalar_one_or_none()` 安全处理不存在的情况
- `delete` 先 `session.get()` 查询再 `session.delete()`——两次数据库往返，对于批量删除可优化为直接 DELETE WHERE
- `_to_entity` 中 `FileType(model.file_type)` 依赖字符串与枚举值匹配
