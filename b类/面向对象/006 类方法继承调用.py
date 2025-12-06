class B:
    a=1
    def __init__(self):
        self.b=2

    def t1(self):
        print("t1")

    @classmethod
    def t2(cls):
        print("t2")

    @staticmethod
    def t3():
        print("t3")

class A(B):
    c=3
    pass

a_obj=A()
print(A.a)
print(a_obj.a)
print(a_obj.b)
A.t2()
A.t3()
print(A.c)

print("www","baidu","com",sep=".")
print("www"+".baidu"+".com")


a=[1,2,3,4,5,6,7,8,9]
print(a[-1:-4:-1])

