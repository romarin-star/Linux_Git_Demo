"""主程序：命令行四则运算计算器"""
import sys
from utils import add, sub, mul, div, mod

# 运算符 -> 函数 的映射表
OPS = {
    "+": add,
    "-": sub,
    "*": mul,
    "x": mul,
    "/": div,
    "%": mod,
}


def calculate(a, op, b):
    """根据运算符调用对应函数"""
    if op not in OPS:
        raise ValueError(f"不支持的运算符: {op}（支持 + - x / %）")
    return OPS[op](a, b)


def main():
    args = sys.argv[1:]
    if len(args) != 3:
        print("用法: python3 main.py <数字1> <运算符> <数字2>")
        return
    try:
        a = float(args[0])
        op = args[1]
        b = float(args[2])
        result = calculate(a, op, b)
    except ValueError as e:
        print(f"输入错误: {e}")
        return
    except ZeroDivisionError as e:
        print(f"计算错误: {e}")
        return
    print(f"结果: {a} {op} {b} = {result}")
    print("计算完毕")

if __name__ == "__main__":
    main()
