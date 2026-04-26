# repository.py

## 概述

文档仓储接口模块，定义 `DocumentRepository` 抽象基类。遵循 DDD 的依赖倒置原则，领域层定义接口，基础设施层提供具体实现。

## 实现功能

- 新增文档：将 Document 实体持久化
- 按 ID 查询：根据 DocumentId 检索单个文档
- 列出全部：返回所有文档实体列表
- 删除文档：按 DocumentId 删除记录

## 输入

| 方法 | 参数 | 类型 | 说明 |
|------|------|------|------|
| add | document | Document | 待持久化的文档实体 |
| get_by_id | document_id | DocumentId | 文档唯一标识 |
| list_all | 无 | — | — |
| delete | document_id | DocumentId | 要删除的文档标识 |

## 输出

| 方法 | 返回值 | 说明 |
|------|--------|------|
| add | Document | 持久化后的文档实体（含数据库生成的字段） |
| get_by_id | Optional[Document] | 找到返回实体，否则返回 None |
| list_all | list[Document] | 所有文档实体列表 |
| delete | None | 无返回值 |

## 依赖

- `abc.ABC` / `abc.abstractmethod`（标准库）：抽象基类
- `src.domain.document.entities.Document`：文档聚合根
- `src.domain.shared.value_objects.DocumentId`：文档 ID 值对象

## 注意事项

- 所有方法均为 `async`，适配异步数据库驱动（asyncpg）
- 接口不假设具体存储实现（SQL/NoSQL/文件），基础设施层可自由替换
- 具体实现在 `src.infrastructure.persistence.document_repository_impl.py`
