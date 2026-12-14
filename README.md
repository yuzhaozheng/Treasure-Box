# Treasure-Box

基于 DeepSeek Harness 的 AI SaaS 底座。产品定义、功能范围和里程碑见 [`docs/PRD.md`](docs/PRD.md)。

仓库按三段拆分：

```text
dsh-agent/   Agent 数据面：DSH 源码、Profile、Cordis 插件和补丁
backend/     Python 控制面：认证、租户、编排、审批、计费、调度
frontend/    产品前端：Web、管理台、API Client、Agent 事件解析
contracts/   跨段只读契约：事件 Schema 与 OpenAPI
deploy/      容器、Kubernetes 和环境模板
```

## 架构原则

- 前端只访问 `backend`，不直连 DSH Web UI 或 DSH 端口。
- `backend` 只通过 Python SDK、JSON-RPC、Profile 文件和 MCP 端点接触 DSH，不导入 DSH 内部 npm 包。
- `dsh-agent` 不包含业务规则。业务工具通过 MCP 提供，Agent 行为改造优先使用 Profile Patch 和 Cordis 插件。
- DSH 源码采用“单仓 + squash 基线”方式放在 `dsh-agent/`。上游完整历史保存在独立参考仓库，本仓只保留固定版本快照和产品改动。
- 运行时数据放在 `var/tenants/<tenant_id>/`，不进入 Git。

## 固定版本

```text
DSH source: dsh-v0.2.3-alpha.4 (da0d9842537f4ce472691d53ad9467eaa5a0b0a8)
Python SDK: deepseek-harness-sdk==0.2.3a3
Python: >=3.10, CI 使用 3.12
Node: >=24.22.3（构建 dsh-agent 时）
```

## 快速开始

### 后端

```powershell
python -m venv backend/.venv
backend\.venv\Scripts\Activate.ps1
python -m pip install -e "backend[dev]"
Copy-Item backend/.env.example backend/.env
$env:DEEPSEEK_API_KEY = "sk-..."
treasure-box-api
```

健康检查：

```text
http://127.0.0.1:8000/healthz
```

### 前端

```powershell
pnpm --dir frontend install
pnpm --dir frontend dev
```

### 测试

```powershell
backend\.venv\Scripts\python.exe -m pytest backend/tests -q
python backend/scripts/export_openapi.py
git diff --exit-code contracts/openapi.json
```

## DSH 升级

```powershell
git remote add dsh-upstream https://github.com/deepseek-ai/deepseek-harness.git
git fetch dsh-upstream --tags
git subtree pull --prefix dsh-agent dsh-upstream <new-tag> --squash
git -C . diff --stat 9054bb0da2 -- dsh-agent
```

升级必须在独立分支验证黄金用例，并更新以下三处：

- `dsh-agent/UPSTREAM.json`
- `backend/pyproject.toml` 中固定的 Python SDK 版本
- `contracts/` 中的事件与 OpenAPI 契约

详细流程见 `docs/upgrade.md`。