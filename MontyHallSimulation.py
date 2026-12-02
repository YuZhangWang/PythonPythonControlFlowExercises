# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# P121 4.6
import random


def SheepCarDoor() -> None:
    """Simulate the Monty Hall problem and report both win rates."""
    while True:
        RawTotal = input("请输入需要进行的实验次数: ")
        try:
            Total = int(RawTotal)
        except ValueError:
            print("请输入一个整数!")
            continue
        if Total <= 0:
            print("实验次数必须大于 0")
            continue
        break

    StayWins = 0
    SwitchWins = 0
    for _ in range(Total):
        ContestantDoor = random.randint(1, 3)
        CarDoor = random.randint(1, 3)
        if ContestantDoor == CarDoor:
            StayWins += 1
        else:
            SwitchWins += 1

    print(f"在{Total}次实验中：")
    print(f"若不更改门，获胜概率为{StayWins / Total:.3%}。")
    print(f"若更改门，获胜概率为{SwitchWins / Total:.3%}。")


if __name__ == "__main__":
    SheepCarDoor()
