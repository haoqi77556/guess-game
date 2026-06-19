"""猜数字游戏 —— 你的第一个 Python 程序。

练习点：随机数、循环、分支、用户输入、异常处理。
运行：在项目根目录执行  python src/main.py
"""

import random


def play() -> None:
    """运行一局猜数字游戏。"""
    answer = random.randint(1, 100)  # 随机生成 1~100 的目标数字
    max_tries = 7                    # 最多猜的次数
    print("我想了一个 1 到 100 之间的数字，你有 7 次机会猜中它！")

    attempt = 0
    while attempt < max_tries:
        raw = input(f"第 {attempt + 1} 次，请输入你猜的数字：")

        # 防止输入的不是数字导致程序崩溃
        if not raw.strip().lstrip("-").isdigit():
            print("  ⚠️ 这不是一个整数，请重新输入（本次不算次数）。")
            continue

        attempt += 1  # 只有有效猜测才消耗机会
        guess = int(raw)
        if guess < answer:
            print("  太小了，往大里猜。")
        elif guess > answer:
            print("  太大了，往小里猜。")
        else:
            print(f"  🎉 猜对了！答案就是 {answer}，你用了 {attempt} 次。")
            return

    # 循环正常结束 = 没猜中
    print(f"机会用完啦，正确答案是 {answer}。下次加油！")


if __name__ == "__main__":
    play()
