def input_num():
    try:
        num=int(input("输入数字"))

    except ValueError:
        print("输入错误")

    else:
        if num%2==0:
            print(f"获取的数据为{num},是偶数")
        else:
            print(f"获取的数据为{num}，是奇数")
    finally:
        print("程序结束")

if __name__=="__main__":
    input_num()



