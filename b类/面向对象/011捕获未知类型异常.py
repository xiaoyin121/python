def input_num():
    try:
        num=int(input("输入整数："))
        result = 8/num
        print(result)

    except Exception as e:
        print(f"出错了")

if __name__ == '__main__':
    input_num()



