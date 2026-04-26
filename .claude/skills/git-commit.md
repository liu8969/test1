---
name: git-commit
description: 帮助团队成员生成符合规范的 Git Commit Message。当你需要写 commit message 或检查已有 message 是否合规时使用此 skill。
---

# Git Commit Message 规范 Skill

当团队成员请求你帮助生成或检查 commit message 时，严格按照以下规范执行。

## 格式要求

```
<type>(<scope>): <subject>

<body>

<footer>
```

## Type（必填，从以下类型中选择最匹配的）

| Type | 使用场景 |
|------|----------|
| `feat` | 新增功能 |
| `fix` | 修复 bug |
| `docs` | 文档变更 |
| `style` | 代码格式调整（空格、缩进、分号等，不影响逻辑） |
| `refactor` | 代码重构（既不新增功能也不修 bug） |
| `perf` | 性能优化 |
| `test` | 测试相关的添加或修改 |
| `chore` | 构建、依赖、脚手架等杂项 |
| `ci` | CI/CD 配置变更 |

## Scope（选填）

说明本次变更的影响范围，例如：`auth`、`api`、`ui`、`db`、`parser` 等。根据改动的文件路径或模块名推断。

## Subject 规则（必填）

- 中文或英文均可，但同一条 message 保持一致
- 不超过 50 个字符
- 使用祈使语气（如"添加"而非"添加了"）
- 结尾不加句号

## Body 规则（选填但推荐）

- 说明变更的**内容**和**原因**
- 每行不超过 72 个字符
- 与 subject 之间空一行

## Footer 规则（选填）

- 关联 Issue：`Closes #123` 或 `Refs #456`
- 破坏性变更以 `BREAKING CHANGE:` 开头

## 工作流程

当用户说"帮我写 commit"或类似请求时：

1. **查看改动**：运行 `git diff --staged` 和 `git diff` 了解变更内容
2. **判断 type**：根据改动性质选择最匹配的 type
3. **推断 scope**：根据改动的文件路径或模块名确定影响范围
4. **生成 message**：按格式生成完整的 commit message
5. **展示确认**：将完整 message 展示给用户，确认后再执行 `git commit`

如果用户已经写了 message 请你检查：
- 逐条对照规范指出不合规的地方
- 给出修改后的完整版本

## 示例

```
feat(auth): 添加 JWT 登录功能

实现基于 JWT 的用户认证流程，包含 Token 生成与验证、登录/登出接口。

Closes #42
```

```
fix(api): 修复用户列表分页数据重复

当 page 参数为 0 时，SQL 查询未正确处理偏移量，导致首页数据重复。

Closes #58
```

```
refactor(db): 提取公共查询方法到 BaseRepository

将各 Repository 中重复的连接和查询逻辑统一抽取。
```

## 注意事项

- 优先遵循项目已有的惯例（如中英文选择、scope 缩写等）
- message 要贴合实际改动，避免"update code"之类笼统描述
- 一次 commit 只做一件事，不要混合无关改动
