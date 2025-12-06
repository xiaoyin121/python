def demo1():
    return int(input("输入一个整数"))

def demo2():
    return demo1()

if __name__ == "__main__":
    try:
        print(demo2())
    except ValueError:
        print("请输入正确的整数")
    except Exception as e:
        print(f"异常错误信息为{e}")