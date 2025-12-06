#属性和功能
class Dog():
    name="小黄"
    legs=4
    
    def sit(self):
        print("在坐着！")
    
    def roll_over(self):
        print("在打滚！")
    
    
    #创建类的对象的过程：类的实例化


alex = Dog()
peiqi = Dog()

print(id(alex))#打印地址
print(id(peiqi))
print(alex.name)
print(alex.legs)

alex.sit()

#调用类属性一定是同一个空间值
print(id(alex.legs))
print(id(peiqi.legs))

print(id(peiqi.sit))
print(id(alex.sit))








