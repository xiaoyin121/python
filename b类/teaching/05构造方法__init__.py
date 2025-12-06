class Dog:
    legs_num =4
    has_hair = True
    has_tail = True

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
# 声明对象
bulldog = Dog()
alex=Dog()
# 赋值实例属性
bulldog.name ="小灰"
bulldog.breed ="斗牛犬"
bulldog.color = "浅灰色"
bulldog.age=5

bulldog.bark()
bulldog.show_info()

alex.name=" alex"
alex.breed="柴犬"
alex.color="黄色"
alex.age=3
alex.bark()
alex.show_info()

# 重复代码，修改需求每个地方都要修改
# 使用自己构造的方法
'''
def init_pro(self):
    bulldog.name ="小灰"
    bulldog.breed ="斗牛犬"
    bulldog.color = "浅灰色"
    bulldog.age=5

def init_pro(self,name,breed,color,age):
    self.name =name
    self.breed =breed
    self.color = color
    self.age=age  

alex.init_pro(name="小灰",breed="斗牛犬",color="浅灰色",age=5)
alex.show_info()
把实例对象属性统一放在函数里，方便调用  


print("__init__执行")
可以发现init是自动执行的，不需要手动调用
如果使用init_pro方法，需要手动调用
用__init__方法代替init_pro方法

类实例化步骤
1. 开辟实例空间
2. 调用__init__()方法，把实例空间的地址传给self
3. 将实例空间地址作为类的实例化的返回值
def __init__(self,name,breed,color,age):
    self.name =name
    self.breed =breed
    self.color = color
    self.age=age  

alex=Dog(name="嘉豪",breed="柴犬",color="黄色",age=3)

先走init才有的alex变量
def __init__(self,name,breed,color,age):
    print("self:::",id(self))
    self.name =name
    self.breed =breed
    self.color = color
    self.age=age 
print("alex:::",id(alex))

alex.show_info(name="嘉豪",breed="柴犬",color="黄色",age=3,weight=10)
__init__要加weight参数
'''

