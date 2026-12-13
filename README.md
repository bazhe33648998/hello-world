<div align="center">

# hello-world

入门练习仓库：一个带单测与 CI 的最小 Python 项目模板。

![CI](https://github.com/bazhe33648998/hello-world/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/github/license/bazhe33648998/hello-world?style=flat-square)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.12-blue?style=flat-square)

</div>

## ✨ 项目说明

保持极小体积，只包含一个可直接运行、也可被测试的函数，适合当作新项目的起步模板：拎走就能用，不会带一堆用不上的依赖。

## 📁 目录结构

```
hello-world/
├── hello.py                 # 主脚本：greet() + main()
├── tests/test_hello.py      # 单元测试（标准库 unittest，无额外依赖）
├── .github/workflows/ci.yml # GitHub Actions：编译检查 + 单测 + 冒烟测试
├── .gitignore
├── LICENSE                  # MIT
└── README.md
```

## 🚀 快速开始

```bash
# 运行
python3 hello.py
# Hello, GitHub!

# 测试
python3 -m unittest discover -s tests -t . -v
```

不需要安装任何第三方包，Python 3.10+ 即可。

## 🧪 作为模板使用

1. 复制仓库结构，把 `hello.py` 换成你的主模块
2. 在 `tests/` 里补对应测试
3. CI 不用改，推上去就会自动在 3.10 / 3.12 上跑

## 📄 许可证

[MIT](./LICENSE) © 2026 bazhe33648998
