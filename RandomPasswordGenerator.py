# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# 随机开柜码
import random


def RandomPassword():
    Seed = int(input("请输入一个随机数种子n(n为整数):"))
    random.seed(Seed)
    PasswordValue = random.choice("ABCDEFGHIJ0123456789")
    for _Index in range(5):
        PasswordValue = "{}{}".format(PasswordValue, random.choice("ABCDEFGHIJ0123456789"))
    print(PasswordValue)


RandomPassword()
