---
name: git-branch
description: 帮助团队成员生成符合规范的 Git 分支名称。当你需要创建新分支或检查已有分支名是否合规时使用此 skill。
---

# Git 分支命名规范 Skill

当团队成员请求你帮助生成或检查分支名称时，严格按照以下规范执行。

## 命名格式

```
<type>/<描述>
```

## 分支类型前缀

| 前缀 | 用途 | 示例 |
|------|------|------|
| `feature/` | 新功能开发 | `feature/user-login` |
| `fix/` | Bug 修复 | `fix/pagination-duplicate` |
| `hotfix/` | 线上紧急修复 | `hotfix/payment-crash` |
| `release/` | 发布分支 | `release/v1.2.0` |
| `refactor/` | 代码重构 | `refactor/database-layer` |
| `docs/` | 文档变更 | `docs/api-reference` |
| `chore/` | 杂项（依赖更新等） | `chore/update-deps` |

## 命名规则

- 描述部分使用短横线 `-` 连接单词，全小写英文
- 简洁明了，能概括分支目的
- 保留分支：
  - `main` — 主分支，保持稳定可发布
  - `develop` — 开发分支，日常开发合并目标

## 工作流程

当用户说"帮我起个分支名"或"创建分支"时：

1. **了解需求**：询问要开发的功能或要修复的 bug
2. **确定类型**：根据需求选择对应的分支前缀
3. **生成名称**：生成符合规范的分支名
4. **展示确认**：将分支名展示给用户确认，确认后再执行 `git checkout -b <分支名>`

如果用户已经起了分支名请你检查：
- 逐条对照规范指出不合规的地方
- 给出修改后的建议名称

## 示例

| 需求 | 生成的分支名 |
|------|-------------|
| 开发用户登录功能 | `feature/user-login` |
| 修复分页数据重复 bug | `fix/pagination-duplicate` |
| 线上支付模块崩溃紧急修复 | `hotfix/payment-crash` |
| 重构数据库访问层 | `refactor/database-layer` |
| v1.2.0 版本发布 | `release/v1.2.0` |
| 更新 API 接口文档 | `docs/api-reference` |
| 升级 lodash 依赖版本 | `chore/update-lodash` |

## 注意事项

- 分支名中的描述部分必须是英文小写 + 短横线，不能使用中文或下划线
- 合并到目标分支后及时删除远程和本地的旧分支
- hotfix 分支从 `main` 创建，合并回 `main` 和 `develop`
- feature/fix 分支从 `develop` 创建，合并回 `develop`
