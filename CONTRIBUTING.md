# 团队协作规范

## 1. Git Commit 信息规则

### 1.1 基本格式

```
<type>(<scope>): <subject>

<body>

<footer>
```

### 1.2 Type（提交类型，必填）

| 类型 | 说明 |
|------|------|
| `feat` | 新功能 |
| `fix` | 修复 bug |
| `docs` | 文档变更 |
| `style` | 代码格式（不影响代码逻辑的变更，如空格、缩进等） |
| `refactor` | 代码重构（既不新增功能也不修复 bug） |
| `perf` | 性能优化 |
| `test` | 测试相关（添加或修改测试） |
| `chore` | 构建工具、依赖、脚手架等杂项变更 |
| `ci` | CI/CD 配置变更 |

### 1.3 Scope（影响范围，选填）

说明本次变更影响的范围，例如：`auth`、`api`、`ui`、`db` 等。

### 1.4 Subject（标题，必填）

- 使用中文
- 长度不超过 50 个字符

### 1.5 Body（正文，选填）

- 详细描述本次变更的**内容**和**原因**
- 每行不超过 72 个字符

### 1.6 Footer（页脚，选填）

- 关联 Issue：`Closes #123` 或 `Refs #456`
- 破坏性变更：以 `BREAKING CHANGE:` 开头，描述不兼容的变更

### 1.7 示例

```
feat(auth): 添加 JWT 登录功能

实现基于 JWT 的用户认证流程，包含：
- Token 生成与验证
- 登录/登出接口

Closes #42
```

```
fix(api): 修复用户列表分页错误导致的数据重复

当 page 参数为 0 时，SQL 查询未正确处理偏移量。

Closes #58
```

---

## 2. Git 分支命名规则

### 2.1 命名格式

```
<type>/<描述>
```

### 2.2 分支类型

| 分支前缀 | 用途 | 示例 |
|----------|------|------|
| `feature/` | 新功能开发 | `feature/user-login` |
| `fix/` | Bug 修复 | `fix/login-error` |
| `hotfix/` | 线上紧急修复 | `hotfix/crash-on-startup` |
| `release/` | 发布分支 | `release/v1.2.0` |
| `refactor/` | 代码重构 | `refactor/database-layer` |
| `docs/` | 文档相关 | `docs/api-guide` |
| `chore/` | 杂项（依赖更新等） | `chore/update-deps` |

### 2.3 命名规则

- 描述部分使用短横线 `-` 连接单词，全小写
- 简洁明了
- 特殊分支：
  - `main` — 主分支，保持稳定可发布
  - `develop` — 开发分支，日常开发合并目标

### 2.4 工作流程

1. 从 `develop`创建功能/修复分支
2. 在分支上开发并提交
3. 提交 Pull Request / Merge Request
4. 代码评审通过后合并到目标分支
5. 删除已合并的分支

---

## 3. 文件说明文档规范

### 3.1 基本原则

每个源文件（代码文件、配置文件等）都需要在同级目录下有一个对应的 Markdown 说明文档，命名为 `<文件名>.md`。

### 3.2 模板

```markdown
# <文件名>

## 概述

简要说明文件的作用和用途。

## 实现功能

- 功能点 1：具体说明
- 功能点 2：具体说明

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| 参数1 | string | 描述 |
| 参数2 | int | 描述 |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| 返回值 | object | 描述 |

## 依赖

- 依赖的其他文件或模块
- 外部库依赖

## 注意事项

- 需要注意的边界条件
- 已知限制
```

### 3.3 示例

假设有一个 `auth.py`，则需要创建 `auth.py.md`：

```markdown
# auth.py

## 概述

用户认证模块，负责 JWT token 的生成与验证。

## 实现功能

- 用户登录：验证用户名密码，返回 JWT token
- Token 验证：解析并验证 JWT token 的有效性
- 权限校验：根据用户角色判断是否有访问权限

## 输入

| 输入项 | 类型 | 说明 |
|--------|------|------|
| username | string | 用户名 |
| password | string | 用户密码（明文，传输需加密） |

## 输出

| 输出项 | 类型 | 说明 |
|--------|------|------|
| token | string | JWT 访问令牌 |
| user_info | dict | 用户基本信息（id, name, role） |

## 依赖

- `config.py`：读取密钥配置
- PyJWT 库：token 编解码

## 注意事项

- Token 默认有效期为 2 小时
- 密钥需通过环境变量注入，禁止硬编码
```

### 3.4 例外情况

以下文件可以不创建对应的说明文档：
- README.md、CONTRIBUTING.md 等顶层项目文档
- 测试文件（如 `test_*.py`），测试用例本身即文档
- 资源文件（图片、字体等）

---

## 4. 其他约定

### 4.1 代码审查

- 每个 PR 至少需要 1 人审查通过方可合并
- 审查重点关注：逻辑正确性、安全性、性能、可读性

### 4.2 测试要求

- 新功能需配套单元测试
- Bug 修复需先补充能复现问题的测试用例
- 合并前 CI 中的所有测试必须通过

---

## 5. 开发环境搭建

### 5.1 包管理器

本项目使用 **uv** 作为 Python 包管理器，替代 pip。

uv 由 Rust 编写，解析和安装速度远快于 pip，且自带锁文件（`uv.lock`）保证依赖版本一致性。

**安装 uv**：

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# 或使用 pip 安装
pip install uv
```

### 5.2 后端开发环境

```bash
# 进入后端目录
cd backend

# 创建虚拟环境并安装所有依赖（自动读取 pyproject.toml 和 uv.lock）
uv sync

# 启动开发服务器
uv run uvicorn src.interfaces.main:app --reload --host 0.0.0.0 --port 8000
```

### 5.3 添加新依赖

```bash
cd backend

# 添加运行时依赖
uv add <package-name>

# 添加开发依赖
uv add --dev <package-name>

# 同步锁文件
uv sync
```

### 5.4 前端开发环境

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 5.5 Docker 基础设施

```bash
# 在项目根目录启动 PostgreSQL + Redis + MinIO
docker compose up -d
```

---

## 附录：Git 规范 Skill

本规范的第 1、2 部分已分别制作成两个 Claude Code Skill：

| Skill | 对应规范 |
|-------|----------|
| `git-commit` | Commit 信息规则（第 1 部分） |
| `git-branch` | 分支命名规则（第 2 部分） |
| `file-doc` | 文件说明文档规范（第 3 部分） |

- Skill 文件：[.claude/skills/](.claude/skills/)
- 使用说明：[docs/git-skill-guide.md](docs/git-skill-guide.md)

在 Claude Code 中说"帮我写 commit"或"帮我起个分支名"即可自动按规范生成。
