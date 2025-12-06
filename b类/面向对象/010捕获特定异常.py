def input_num():
    try:
        num=int(input("输入整数："))
        result = 8/num
        print(result)

    except ValueError:
        print("请输入正确的整数")
        input_num()
    except ZeroDivisionError:
        print("除0错误")

if __name__ == '__main__':
    input_num()


