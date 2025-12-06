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


alex.age=30#在自己的存储空间创建变量
print(alex.age)
'''
会报错，alex.sit=777会在自己的空间内创建sit变量,优先查找自己
空间的内容，得到777，777（）是错误的，数字不能被调用
alex.sit=777
alex.sit()
'''
#实例对象.变量   查询顺序：【实例空间，类空间，父类空间】

peiqi.sit()

alex.legs=9#优先在自己空间找，所以是9
print(alex.legs)




