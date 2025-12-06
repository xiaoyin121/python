class Car(object):
    total_cars = 0

    def __init__(self, make, model):
        self.make = make
        self.model = model

    def accelerate(self):
        print(f"一辆{self.make}的{self.model}正在加速")

'''
car1 = Car(make="宝马", model="730")
car1.accelerate()
car1.total_cars = 1
print(car1.total_cars)
# 实例对象的修改永远不会影响类属性的值
# 实例对象.属性 = 值   ：操作的一定是该实例空间
car2 = Car(make="大众", model="桑塔纳")
print(car2.total_cars)
'''


# 修改类空间的属性值
car1 = Car(make="宝马", model="730")
Car.total_cars = Car.total_cars + 1

car2 = Car(make="大众", model="桑塔纳")
Car.total_cars = Car.total_cars + 1

print(Car.total_cars)    # 变成了2，直接把类当成对象去调用total_cars

