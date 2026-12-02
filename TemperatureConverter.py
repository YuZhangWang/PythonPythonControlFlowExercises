# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# P121 4.7
def ConvertTemperature(TemperatureText: str) -> str | None:
    """Convert a temperature written as a number followed by C or F."""
    CleanText = TemperatureText.strip()
    if len(CleanText) < 2:
        return None

    UnitValue = CleanText[-1].upper()
    try:
        NumberValue = float(CleanText[:-1])
    except ValueError:
        return None

    if UnitValue == "F":
        return f"{(NumberValue - 32) / 1.8:.2f}C"
    if UnitValue == "C":
        return f"{NumberValue * 1.8 + 32:.2f}F"
    return None


if __name__ == "__main__":
    while True:
        TemperatureText = input("请输入带有符号的温度值: ")
        ConvertedTemperature = ConvertTemperature(TemperatureText)
        if ConvertedTemperature is not None:
            print(f"转换后的温度是:{ConvertedTemperature}")
            break
        print("输入的格式错误!")
