class Dog():
    
    def __init__(self,name,bleed,age,color,weight):
        self.name=name
        self.bleed=bleed
        self.age=age
        self.color=color
        self.weight=weight
        
    def bite(self):
        print(f"狗在狂吠")
    
    def show_info(self):
        print(f"名字：{self.name},品种：{self.bleed},年龄：{self.age},颜色：{self.color},体重：{self.weight}")
    
    

# alex.name="李杰"
# alex.bleed="萨摩耶"
# alex.age=9
# alex.color="red"
# alex.show_info()
alex=Dog(name="李杰",bleed="萨摩耶",age=10,weight=66,color="red")

alex.show_info()

