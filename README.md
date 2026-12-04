# QuickCalc

一个使用 Python 标准库 `decimal.Decimal` 实现的轻量命令行计算器，无需安装第三方依赖。

## 使用方法

```bash
python3 main.py add 12 8
python3 main.py subtract 12 8
python3 main.py multiply 2.5 4
python3 main.py divide 10 4
```

支持的操作：`add`、`subtract`、`multiply`、`divide`。除数为零时会输出错误信息并以非零状态退出。
