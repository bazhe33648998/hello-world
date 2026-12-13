"""最小可用的入门示例：一个可测试的 greet 函数。"""

from __future__ import annotations

DEFAULT_NAME = "GitHub"


def greet(name: str = DEFAULT_NAME) -> str:
    """返回一句问候语。"""
    name = (name or "").strip() or DEFAULT_NAME
    return f"Hello, {name}!"


def main() -> None:
    print(greet())


if __name__ == "__main__":
    main()
