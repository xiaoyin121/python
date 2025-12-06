class Car(object):
    # 类属性
    total_cars = 0
    def __init__(self, make, model):
        self.make = make
        self.model = model

    # 实例方法
    def accelerate(self):
        print(f"一辆{self.make}的{self.model}正在加速")

car1=Car("奔驰","E300")
car1.accelerate()
car1.total_cars=1
print(car1.total_cars)
# 操作实例空间的属性，不会影响类属性
car2=Car("宝马","X5")
print(car2.total_cars)
# 修改类属性

# 类也是一个对象，既然是对象，就可以调用空间存储的属性和方法，和实例对象一样
'''
class Car(object):
    # 类属性
    total_cars = 0
    def __init__(self, make, model):
        self.make = make
        self.model = model
        Car.total_cars += 1
    # 实例方法
    def accelerate(self):
        print(f"一辆{self.make}的{self.model}正在加速")

'''
# 每有一辆车，total_cars就会增加1？

