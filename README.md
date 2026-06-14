# practice-lab

一个轻量的 Python 项目雏形，适合你手动练习：

- 写模块和函数
- 补单元测试
- 练习包结构
- 练习命令行入口

## 目录结构

```text
.
├── pyproject.toml
├── README.md
├── src/
│   └── practice_lab/
│       ├── __init__.py
│       └── main.py
└── tests/
    └── test_smoke.py
```

## 快速开始

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
practice-lab
```

## 你可以从这里开始练

- 在 `src/practice_lab/` 下新建模块
- 给模块补函数和类
- 在 `tests/` 里写测试
- 把 `main.py` 改成你自己的命令行程序
