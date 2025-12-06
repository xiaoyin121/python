class Animal:
    a=1
    _b=2 #受保护的
    # __c=3 #私有的

    def t1(self):
        print("t1")

    def _t2(self):
        print("t2")

    # def __t3(self):
    #     print("t3")

    def __init__(self):
        print("init")

class Person(Animal):
    def test(self):
        print(self.a)
        print(self._b)
        # print(self.__c)
        self.t1()
        self._t2()
        # self.__t3()
        self.__init__()

p=Person()
p.test()