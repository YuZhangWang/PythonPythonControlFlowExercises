# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# 数列求和
def SummationOfSequence() -> None:
    """Calculate the requested reciprocal series with validated input."""
    while True:
        RawCount = input("请输入一个自然数: ")
        try:
            Count = int(RawCount)
        except ValueError:
            print("请输入一个自然数!")
            continue
        if Count <= 0:
            print("请输入一个正整数!")
            continue
        break

    SeriesSum = 0.0
    StartValue = 1 if Count % 2 != 0 else 2
    for Denominator in range(StartValue, Count + 1, 2):
        SeriesSum += 1 / Denominator
    print(f"{SeriesSum:.2f}")


if __name__ == "__main__":
    SummationOfSequence()
