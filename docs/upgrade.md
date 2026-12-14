# DSH 升级流程

基线：

```text
tag: dsh-v0.2.3-alpha.4
commit: da0d9842537f4ce472691d53ad9467eaa5a0b0a8
baseline merge commit: 9054bb0da2
```

## 流程

```powershell
git switch -c upgrade/dsh-<version>
git fetch dsh-upstream --tags
git subtree pull --prefix dsh-agent dsh-upstream <new-tag> --squash

# 更新后端 SDK 固定版本
# backend/pyproject.toml: deepseek-harness-sdk==<matching-version>

python -m pip install -e "./backend[dev]"
python -m pytest backend/tests -q
python backend/scripts/export_openapi.py
python scripts/check-dsh-patch-budget.py

# 跑黄金用例与真实会话
```

确认后更新 `dsh-agent/UPSTREAM.json`、`dsh-agent/YOUR_PATCHES.md` 和产品镜像版本。

## 回滚

升级分支不合入即回滚。产品发布 Tag 必须记录：

```text
upstream tag
subtree baseline commit
Python SDK version
our-bundles version
```