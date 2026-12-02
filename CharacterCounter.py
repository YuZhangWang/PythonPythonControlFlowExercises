# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# P121 4.2
def CountDifferentCharacters():
    Text = input("请输入一行字符:\n")
    English, NumberValue, SpaceValue, OtherValue = 0, 0, 0, 0
    for Index in Text:
        if (Index >= "a" and Index <= "z") or (Index >= "A" and Index <= "Z"):
            English += 1
        elif Index in "0123456789":
            NumberValue += 1
        elif Index == " ":
            SpaceValue += 1
        else:
            OtherValue += 1
    print(
        "英文字符数为{},数字字符数为{},空格字符数为{},其他字符数为{}".format(
            English, NumberValue, SpaceValue, OtherValue
        )
    )


CountDifferentCharacters()
