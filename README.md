# pairwise-rate-prompt-freq

## 领域

应用开发

## 主题

评分邀请频控与时机

## 说明

频控按持久计数、窗口按冷却时长、返回按关闭状态。

## 目录

- `mobile/__init__.py`
- `mobile/rateprompt.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_rateprompt.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
