# 团队协作规范 Skill 使用说明

本项目提供了三个 Claude Code Skill，分别用于生成符合规范的 commit message、分支名称和文件说明文档。

---

## Skill 一：git-commit（Commit Message 生成）

### 怎么用？

在 Claude Code 中用自然语言描述需求即可。

**场景：写 Commit Message**

> 帮我写一个 commit message

Claude 会：
1. 检查 `git diff --staged` 和 `git diff` 了解改动
2. 自动判断改动类型（feat / fix / docs …）
3. 推断影响范围（scope）
4. 按规范格式生成完整 message 并展示给你确认

**也可以直接描述改动**：
> 我刚修了用户登录时密码为空导致的崩溃，帮我写 commit

Claude 会生成：
```
fix(auth): 修复密码为空时的登录崩溃

当用户未输入密码点击登录时，服务器端未做空值校验导致崩溃。
现已添加前端和后端双重校验。

Closes #71
```

**场景：检查已有 Message**

> 这个 commit message 符合规范吗："update code"

Claude 会指出问题并给出修改建议。

### 一句话总结

| 你要做的事 | 直接说 |
|-----------|--------|
| 写 commit | "帮我写 commit" |
| 检查 message | "这个 message 符合规范吗：..." |

---

## Skill 二：git-branch（分支命名）

### 怎么用？

**场景：创建分支**

> 我要开发用户头像上传功能，帮我起个分支名

Claude 会生成：
```
feature/user-avatar-upload
```

> 创建并切换到新分支：修复搜索框输入中文时的乱码

Claude 会生成 `fix/search-chinese-encoding` 并执行切换。

**场景：检查已有分支名**

> 分支名 fix-bug 符合规范吗？

Claude 会指出：
```
不符合规范。问题：
1. 缺少 type/ 前缀，正确格式应为 fix/bug-description
2. "bug" 太笼统，应该描述具体修复的问题

建议改为：fix/password-empty-check
```

### 一句话总结

| 你要做的事 | 直接说 |
|-----------|--------|
| 起分支名 | "帮我起个分支名：XXX 功能" |
| 创建并切换 | "创建分支：XXX" |
| 检查分支名 | "分支名 XXX 符合规范吗？" |

---

## Skill 三：file-doc（文件说明文档生成）

### 怎么用？

**场景：为新文件生成文档**

> 为 auth.py 生成说明文档

Claude 会：
1. 阅读 auth.py 的完整内容
2. 分析文件的核心职责、实现的功能、输入输出、依赖关系
3. 按规范模板在同级目录生成 `auth.py.md`
4. 告知你文档已生成

**场景：为已有文件补文档**

> 帮我给 src/utils/helper.js 生成说明文档

Claude 会生成包含以下章节的完整文档：

```markdown
# helper.js

## 概述
## 实现功能
## 输入
## 输出
## 依赖
## 注意事项
```

**例外**：以下文件不需要生成说明文档，Claude 会直接告知你：
- README.md、CONTRIBUTING.md 等顶层项目文档
- 测试文件（test_*.py 等）
- 图片、字体等资源文件

### 一句话总结

| 你要做的事 | 直接说 |
|-----------|--------|
| 生成文档 | "为 XXX 文件生成说明文档" |
| 批量生成 | "为 src/ 下所有 Python 文件生成说明文档" |

---

## 规范速查

### Commit 格式
```
type(scope): 简短描述

详细说明（可选）

Closes #123（可选）
```

| Type | 用途 |
|------|------|
| `feat` | 新增功能 |
| `fix` | 修复 bug |
| `docs` | 文档变更 |
| `refactor` | 代码重构 |
| `perf` | 性能优化 |
| `test` | 测试相关 |
| `chore` | 杂项 |

### 分支格式
```
type/描述-用-短横线-连接
```

| 前缀 | 用途 |
|------|------|
| `feature/` | 新功能 |
| `fix/` | Bug 修复 |
| `hotfix/` | 线上紧急修复 |
| `release/` | 发布 |
| `refactor/` | 重构 |
| `docs/` | 文档 |

### 文件文档格式
```
<文件名>.md 放在源文件同级目录

含：概述、实现功能、输入、输出、依赖、注意事项
```

---

## 小提示

- 提交前用 `git diff --staged` 确认暂存了正确的改动
- 分支合并后及时清理远程和本地的旧分支
- 不确定用什么 type 或前缀时，直接问 Claude
- 文件说明文档尽量在写代码的同时生成，避免事后补
