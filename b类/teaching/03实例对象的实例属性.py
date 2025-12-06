# 声明类
class Dog:
    # 类属性
    legs_num=4
    has_hair=True
    has_tail=True   

    # 方法
    def bark(self):
        print("狗狂吠")

    def bite(self):
        print("狗咬人")

    def fetch(self):
        print("狗捡球")
        
        
alex=Dog()
peiqi=Dog()

# 实例属性赋值：实例对象.属性名=值  向实例对象的空间中添加属性和值或修改
alex.name="嘉豪"
alex.age=10
print(alex.name)
print(alex.age)

# print(peiqi.name)
# print(peiqi.age)
# alex.bark=100
peiqi.bark()
# 正常的狗有4条腿，特殊情况3条腿
alex.legs_num=3

