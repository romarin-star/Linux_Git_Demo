"""工具模块：四则运算函数"""


def add(a, b):
    """加法"""
    return a + b


def sub(a, b):
    """减法"""
    return a - b


def mul(a, b):
    """乘法"""
    return a * b


def div(a, b):
    """除法，除数为 0 时报错"""
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a / b


def mod(a, b):
    """取余，除数为 0 时报错"""
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a % b
