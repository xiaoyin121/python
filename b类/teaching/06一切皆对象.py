s=str("hello")
print(s,type(s))
s.upper()
print(s.upper())

l=list((1,2,3))
print(l,type(l))

class Dog:
    def __init__(self,name,breed,color,age):
        self.name =name
        self.breed =breed
        self.color = color
        self.age=age  

# 任何一个实例对象都属于本身的类型
# 自定义类型对象属于可变数据类型
alex=Dog(name="嘉豪",breed="柴犬",color="黄色",age=3)
print(alex)
print(type(alex))
# 实例对象也是一等公民:变量传递、可以作为函数参数、可以作为返回值返回
'''
变量传递
x=alex
print(x.name)
print(x.age)
alex.age=4
print(x.age)
'''
'''
作为参数传入
def foo(x):
    print(x)
    print(type(x))
    
foo(alex) # 实例对象alex作为实参传入foo
'''
'''
作为返回值返回
def test():
    peiqi=Dog(name="佩奇",breed="柴犬",color="黄色",age=1)
    return peiqi
    
pq=test()
print(pq.name)
print(pq.age)
'''



