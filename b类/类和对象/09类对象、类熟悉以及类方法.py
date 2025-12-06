class Car(object):
    total_cars = 0

    def __init__(self, make, model):
        self.make = make
        self.model = model
        Car.total_cars = Car.total_cars + 1

    def accelerate(self):
        print(f"一辆{self.make}的{self.model}正在加速")


# 修改类空间的属性值
car1 = Car(make="宝马", model="730")


car2 = Car(make="大众", model="桑塔纳")

print(Car.total_cars)    # 变成了2，直接把类当成对象去调用total_cars


car1.accelerate()

# 通过类对象.实例方法

Car.accelerate(car2)

