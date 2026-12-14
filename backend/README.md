# Backend

Python 控制面。核心接缝是 `treasure_box.runtime.port.AgentRuntime`，DSH SDK 只允许出现在 `treasure_box.runtime.dsh` 中。

## 本地运行

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
Copy-Item .env.example .env
$env:DEEPSEEK_API_KEY = "sk-..."
treasure-box-api
```

## 测试

```powershell
python -m pytest tests -q
python scripts/export_openapi.py
```