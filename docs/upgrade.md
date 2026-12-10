# DSH 升级流程

```powershell
# 1. 查看可用版本
git -C agent-base/deepseek-harness fetch --tags --prune
git -C agent-base/deepseek-harness tag --list "dsh-v*" --sort=-v:refname

# 2. 在独立分支验证
git switch -c upgrade/dsh-<version>

# 3. 切换子模块版本
git -C agent-base/deepseek-harness switch --detach dsh-v<version>
git add agent-base/deepseek-harness

# 4. 更新 Python SDK 固定版本
#    修改 pyproject.toml 后重新安装
pip install -e ".[dev]"

# 5. 验证
pytest
python -m compileall src
treasure-box-worker "执行一条冒烟任务"
```

升级前检查 DSH 的 Release Notes 和 `docs/upgrade-guide/`，并备份 `DSH_HOME`。

不要只升级 `deepseek-harness-sdk` 而让子模块仍停在旧版本；二者必须是刻意选择、经过测试的组合。