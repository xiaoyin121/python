class Animal(object):
    def jiao(self):
        pass

class Dog(Animal):
    def jiao(self):
        print(f"汪汪汪")

class Cat(Animal):
    def jiao(self):
        print(f"喵喵喵")

def test(animal):
    animal.jiao()

a=Dog()
b=Cat()

test(a)
test(b)