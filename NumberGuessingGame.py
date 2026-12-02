# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# P121 4.5
import random


def ForecastFigures() -> None:
    """Run a number-guessing game with validated integer input."""
    Presupposition = random.randint(0, 100)
    GuessCount = 0

    while True:
        RawGuess = input("请通过键盘输入一个数来猜测预设的数: ")
        try:
            Guess = int(RawGuess)
        except ValueError:
            print("输入的内容必须为整数!")
            continue

        GuessCount += 1
        if Guess > Presupposition:
            print("遗憾，太大了")
        elif Guess < Presupposition:
            print("遗憾，太小了")
        else:
            print(f"预测{GuessCount}次，你猜中了!")
            return


if __name__ == "__main__":
    ForecastFigures()
