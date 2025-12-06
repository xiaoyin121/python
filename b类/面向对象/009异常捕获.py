def input_num():
    # 定义输入数据函数
    try:
        num=int(input("输入数字："))
        print(f"获取的数据为{num}")
    except:
        print(f"输入错误")

if __name__ == '__main__':
    input_num()

