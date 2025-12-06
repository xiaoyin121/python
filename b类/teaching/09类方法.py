class Car(object):
    # 类属性
    total_cars = 2
    def __init__(self, make, model):
        self.make = make
        self.model = model
        Car.total_cars += 1  # 可以写成self.__class__.total_cars += 1,意思是当前实例对象对应的类，这种写法避免代码维护

    # 实例方法
    def accelerate(self):
        print(f"一辆{self.make}的{self.model}正在加速")
        
    @classmethod
    def show_total_cars(cls):
        print(id(cls))
        print(f"当前有 {cls.total_cars}辆车") # 可以写Car.total_cars,但是维护成本高，用cls更方便，因为cls可以接收类对象

# 用类对象调用类方法，cls接收类对象Car
Car.show_total_cars()
print(id(Car))