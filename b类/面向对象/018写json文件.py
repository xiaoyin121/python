import json
b={"color":"red","weight":33}
with open(r"F:\python\python\面向对象\python\b类\面向对象\file\b.json",'w',encoding='utf-8') as f:
    json.dump(b,f)

with open(r"F:\python\python\面向对象\python\b类\面向对象\file\b.json",encoding='utf-8')as f:
    data = json.load(f)
    print(data)