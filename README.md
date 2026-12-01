# pairwise-conversation-context-trim

## 领域

应用开发

## 主题

对话上下文裁剪与缓存前缀

## 说明

预算按实际分词、保留按语义锚点、缓存按内容哈希。

## 目录

- `ai/__init__.py`
- `ai/ctxtrim.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_ctxtrim.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
