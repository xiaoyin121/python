# 改用正斜杠，或者路径前加r
# with open(r"F:\python\python\面向对象\python\b类\面向对象\file\01.txt",
#           encoding="utf-8") as file:
#     # text = file.read()
#     # text = file.readline()
#     text = file.readline() # 一次取一行
#     print(text)
#     b=file.readline()
#     print(b)


# 读取大文件
# with open(r"F:\python\python\面向对象\python\b类\面向对象\file\01.txt",
#           encoding="utf-8") as file:
#     while True:
#         t=file.readline()
#         if t=='':
#             break
#         else:
#             print(t,end="")

with open(r"F:\python\python\面向对象\python\b类\面向对象\file\01.txt",
          encoding="utf-8") as file:
    while True:
        t=file.readline() # 文件读完了，返回空字符串
        if t:    # 空字符串 是 False, ⾮空字符串是True
            print(t,end="")
        else:
            break