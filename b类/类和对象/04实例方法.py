#属性和功能
class Dog():
    
    
    def bite(self,person):#这里的self叫什么无所谓，和实例对象alex是一样的
        #print("alex",self)
        print(f"{self.name}{self.age}岁，这个狗咬{person}")
    
    def roll_over(self):
        print("在打滚！")
    
    def show_info(self):
        print(f"名字：{self.name},品种：{self.lei}")
    
    #创建类的对象的过程：类的实例化


alex = Dog()
peiqi = Dog()
alex.name="小狗"
alex.age=10 
alex.lei="萨摩亚"
print("alex",alex)
alex.roll_over()

#peiqi.bite()

alex.bite("张三")    #sit函数加参数后，实例化对象也需要加参数

alex.bite("yin")

alex.show_info()

