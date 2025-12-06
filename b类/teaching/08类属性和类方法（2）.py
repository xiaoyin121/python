class Car(object):
    # 类属性
    total_cars = 0
    def __init__(self, make, model):
        self.make = make
        self.model = model
        Car.total_cars += 1  # 每有一辆车，total_cars就会增加1

    # 实例方法
    def accelerate(self):
        print(f"一辆{self.make}的{self.model}正在加速")

car1=Car("奔驰","E300")
car2=Car("宝马","X5")
print(Car.total_cars)

# 实例对象调用accelerate方法
car1.accelerate()
car2.accelerate()

# 了解：通过类对象.实例方法调用实例方法,这种方式需要添加参数，因为self必须要接收参数
car3=Car("奥迪","A4")
Car.accelerate(car3)
