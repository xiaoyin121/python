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
        
# 创建类的对象的过程叫：类的实例化：类(),其他语言new 类()

# (1) heihu和peiqi的内存地址不同
heihu=Dog()   # 开辟一块独立的属于实例的空间，将空间地址作为返回值
# print(heihu.legs_num)
print(id(heihu))

peiqi=Dog()
print(id(peiqi))

print(f"黑虎腿属性空间地址：{id(heihu.legs_num)}")
print(f"黑虎毛属性空间地址：{id(heihu.has_hair)}")
print(id(heihu.bark()))
print(id(heihu.bite()))
print(id(heihu.bark))
print(id(heihu.bite))
# 类的空间地址和类的类型
print(f"类的空间地址：{id(Dog)}")
print(f"类的类型：{type(Dog)}")

'''
1. heihu.bite()（加括号）
当你调用heihu.bite()时，实际上是执行了这个方法，id()获取的是方法执行后返回值的内存地址。
比如如果bite()方法返回一个字符串"咬了一口"，那么id(heihu.bite())就是这个字符串对象的地址。
2. heihu.bite（不加括号）
当你写heihu.bite时，并没有执行方法，而是获取了方法本身这个对象的内存地址。
在 Python 中，方法是 “可调用对象”，它自身也占据一块内存空间，和它调用后返回的结果是两个不同的对象。
加括号：你拿到的是方法运行结果的地址。
不加括号：你拿到的是方法这个对象本身的地址。
'''''
# （2）实例对象通过句点符号调用类的属性和方法
# 优先从自己的空间寻找
print(heihu.legs_num)
print(peiqi.has_hair)

# heihu.legs_num=3
print(id(heihu.legs_num))
print(id(peiqi.legs_num))
print(id(heihu.bark))
print(id(peiqi.bark))