s=str("hello")
print(s,type(s))
s.upper()

l=list((1,2,3))
l.append(4)
print(l)

d=dict({"ee":"22"})

print(d.keys())


class Dog():

    def __init__(self, name, bleed, age, color, weight):
        self.name = name
        self.bleed = bleed
        self.age = age
        self.color = color
        self.weight = weight

    def bite(self):
        print(f"狗在狂吠")

    def show_info(self):
        print(f"名字：{self.name},品种：{self.bleed},年龄：{self.age},颜色：{self.color},体重：{self.weight}")


# alex.name="李杰"
# alex.bleed="萨摩耶"
# alex.age=9
# alex.color="red"
# alex.show_info()
alex = Dog(name="李杰", bleed="萨摩耶", age=10, weight=66, color="red")

alex.show_info()

print(alex)
print(type(alex))#实例的类型
alex.age=30
print(alex.age)

#变量传递
x=alex
print(x.name)
print(x.age)
alex.age=666
print(x.age)

def bar(y):
    print(y,type(y))
    y.age=9999
bar(alex)
print(alex.age)

def test():
    peiQi=Dog(name="武大郎",bleed="野狗",color="黑色",age=88,weight=22)

    return peiQi
pq=test()
print(pq.name)
print(pq.age)
