# unit_of_work.py

## 概述

工作单元模块，实现 DDD 的 Unit of Work 模式。管理数据库会话的生命周期，确保在一次业务操作中多个 Repository 变更在同一事务中提交或回滚。

## 实现功能

- 会话管理：`__aenter__` 创建 AsyncSession，`__aexit__` 自动 commit/rollback 并关闭
- Repository 注入：进入上下文时自动创建 `DocumentRepositoryImpl` 实例
- 显式提交/回滚：`commit()` 和 `rollback()` 方法支持手动控制事务
- 异步上下文管理器：支持 `async with` 语法

## 输入

无构造函数参数——会话通过 `async_session_factory()` 在 `__aenter__` 时按需创建。

## 输出

| 属性/方法 | 类型 | 说明 |
|-----------|------|------|
| document_repository | DocumentRepository | 当前会话绑定的文档仓储 |
| commit() | coroutine | 提交当前事务 |
| rollback() | coroutine | 回滚当前事务 |

## 依赖

- `sqlalchemy.ext.asyncio.AsyncSession`
- `src.domain.document.repository.DocumentRepository`：仓储抽象接口
- `src.infrastructure.persistence.database.async_session_factory`：会话工厂
- `src.infrastructure.persistence.repositories.DocumentRepositoryImpl`：仓储实现

## 注意事项

- `__aexit__` 中异常不为 None 时自动回滚，无异常时自动提交——无需手动 try/except
- 当前仅绑定了 `document_repository`，如需支持更多聚合需在子类或实例化时注入
- 继承 `ABC` 抽象类，为后续扩展（如 SqlAlchemyUnitOfWork、测试用 FakeUnitOfWork）提供接口约束
