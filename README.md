# Treasure-Box

一个以 Python 为产品开发语言、以 DeepSeek Harness（DSH）为智能体运行时的 Agent 产品底座。

## 架构边界

```text
Treasure-Box
├─ agent-base/deepseek-harness/   # DSH 官方源码子模块，固定版本
├─ apps/                          # 可执行入口
├─ src/treasure_box/              # Python 产品代码
│  ├─ api/                        # FastAPI
│  ├─ agent_runtime/              # DSH SDK 适配层
│  └─ worker/                     # Agent 执行入口
├─ profiles/                      # 产品 Agent Profile / Cordis Patch
├─ tests/
└─ docs/
```

产品代码通过 `deepseek-harness-sdk` 驱动 DSH。`agent-base/deepseek-harness` 只作为固定版本的智能体底座和源码参考，不直接成为产品仓库根目录。

## 环境要求

- Python 3.10+
- Git
- 首次克隆后初始化子模块

```powershell
git clone --recurse-submodules git@github.com:yuzhaozheng/Treasure-Box.git
```

如果已经克隆但子模块为空：

```powershell
git submodule update --init --recursive
```

## 安装

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## 配置

```powershell
Copy-Item .env.example .env
$env:DEEPSEEK_API_KEY = "sk-..."
```

DSH 会话、Profile 和凭据状态保存在 `DSH_HOME` 中。默认使用项目内的 `.dsh-home`，需要隔离时请显式修改。

## 运行

启动 API：

```powershell
treasure-box-api
```

打开：

```text
http://127.0.0.1:8000/healthz
```

运行一次 Agent 任务：

```powershell
treasure-box-worker "检查当前工作区并给出改进建议" --session-id demo-001
```

## DSH 版本

当前固定：

```toml
deepseek-harness-sdk==0.2.3a3
agent-base/deepseek-harness @ dsh-v0.2.3-alpha.4
```

升级时必须同时更新 Python SDK、子模块指针、产品测试和 Profile 兼容性。详细流程见 `docs/upgrade.md`。

## 重要约束

- 不要让 FastAPI 请求线程长时间直接运行 Agent；生产执行应进入队列和 Worker。
- 不要把 DSH 原始事件格式直接暴露给产品前端。
- 不要在多个租户之间共享 `DSH_HOME` 或工作区。
- 不要把租户身份交给模型参数决定。
- 生产环境应使用容器和受限权限运行 Agent。