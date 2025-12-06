class Cars(object):
    total_cars = 0

    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.__class__.total_cars += 1  # 可以不用一直修改类对象的名字

    def accelerate(self):
        print(f"一辆{self.make}的{self.model}正在加速")

# 类方法，必须加@classmethod
    @classmethod
    def show_total(cls):
        print(id(cls))
        print(f"当前的total_cars{cls.total_cars}")


print(id(Cars))
Cars.show_total()
car1=Cars(make='海盗',model='666')

Cars.show_total()