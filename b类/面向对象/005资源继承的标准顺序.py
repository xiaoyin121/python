class Base1:
    def method_a(self):
        print("来自 Base1 的 A 方法")

class Base2:
    def method_b(self):
        print("来自 Base2 的 B 方法")

class Derived(Base1, Base2):
    # Derived 既没有 method_a 也没有 method_b
    def method_c(self):
        print("来自 Derived 的 C 方法")

# 实例化
obj = Derived()

print(Derived.mro())

obj.method_b()