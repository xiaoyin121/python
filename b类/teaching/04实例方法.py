# 声明类
class Dog:
    # 类属性
    legs_num=4
    has_hair=True
    has_tail=True   

    # 方法
    def bark(self):
        print("self:::",self)
        print("狗狂吠")

    def bite(self,target):
        print(f"正在咬{target}")

    def fetch(self):
        print("狗捡球")

alex=Dog()
peiqi=Dog()

# self代表形参，它可以是任何变量，self是一种规范，让人一眼就能看明白
print("alex:::",alex)
alex.bark()

peiqi.bark()
# alex 传递给self，self代表alex，小米传递给target
alex.bite("小米")
alex.bite("张三")

'''
alex.name="嘉豪"
def bite(self,target):
    print(f"{self.name}狗咬{target}")
'''

'''
 def show_info(self):
    print(f"名字:{self.name}，品种:{self.breed}，颜色:{self.color}，年龄:{self.age}")
其余实例属性注释掉，写入show_info方法，alex.bark()也不会报错，因为没有执行
'''