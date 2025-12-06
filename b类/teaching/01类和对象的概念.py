class Dog:
    legs_num=4
    has_hair=True
    has_tail=True   

    def bark(self):
        print("狗狂吠")

    def bite(self):
        print("狗咬人")

    def fetch(self):
        print("狗捡球")

class bird:
    legs_num=2
    has_wings=True
    has_teeth=False

    def fly(self):
        print("鸟飞翔")

    def eat_worm(self):
        print("鸟吃虫子")

    def nest(self):
        print("鸟筑巢")
# 实例化一个狗对象
heihu=Dog()
print(heihu.legs_num)




