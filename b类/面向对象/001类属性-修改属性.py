class Money():


    age=20
    count=5
    color="red"


one=Money()
# del Money.age 删除类属性
one.age=10

print(one.age)
print(Money.age)
Money.aaa=222
print(Money.aaa)
print(one.aaa)

