class Dog:
    # 构造方法
    def __init__(self, name, breed, color, age):
        self.name = name
        self.breed = breed
        self.color = color
        self.age = age
    
    # 实例方法
    def eat(self):
        print(f"{self.name}正在吃东西。")
    
    def run(self):
        print(f"{self.name}正在跑。")
    
    def sleep(self):
        print(f"{self.name}正在睡觉。")
    
    def bark(self):
        print(f"{self.name}正在狂吠。")
    
    def show_info(self):
        print(f"名字:{self.name}，品种:{self.breed}，颜色:{self.color}，年龄:{self.age}")