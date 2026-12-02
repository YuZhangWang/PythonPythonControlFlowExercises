# @author: YuZhangWang
# @date: 2022-02-13 17:31:43
# @link: https://yuzhang.wang/

# 用户登录的三次机会
def SignIn():
    Index = 0
    for Index in range(3):
        Name = input()
        Password = input()
        if Name == "Kate" and Password == "666666":
            print("登录成功！")
            break
        Index = Index + 1
    if Index == 3:
        print("3次用户名或者密码均有误！退出程序")


SignIn()
