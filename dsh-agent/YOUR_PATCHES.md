# 产品改动清单

上游基线：

```text
tag: dsh-v0.2.3-alpha.4
commit: da0d9842537f4ce472691d53ad9467eaa5a0b0a8
```

当前没有 L3 上游源码补丁。

自定义内容只允许放在以下目录：

- `our-bundles/`
- `our-profiles/`
- `patches/`
- `YOUR_PATCHES.md`
- `UPSTREAM.json`

规则：

1. 先使用 Profile Patch（L1）。
2. 再使用 Cordis 插件或 MCP（L2）。
3. 只有 L1/L2 都无法满足时才修改上游源码，并在本文件记录原因、上游版本和重放方式。
4. L3 修改文件预算为 30 个；超过预算需要产品架构评审。
5. 每次升级运行 `python scripts/check-dsh-patch-budget.py`。