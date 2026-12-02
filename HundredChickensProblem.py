# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# (2)百钱买百鸡
def HundredDollarsForChickens():
    CockValue = 1
    HenValue = 1
    ChickValue = 1
    for CockValue in range(21):
        for HenValue in range(34):
            for ChickValue in range(101):
                if CockValue * 5 + HenValue * 3 + ChickValue == 100:
                    print("公鸡有{}只，母鸡有{}只，小鸡有{}只".format(CockValue, HenValue, ChickValue))
                    break


HundredDollarsForChickens()
