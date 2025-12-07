import json
with open(r"F:\python\python\面向对象\python\b类\面向对象\file\data.json",encoding="utf-8") as file:
    data = json.load(file)
    # print(data)
    name=data.get("name")
    print(name)

    numbers=data.get("numbers")
    print(numbers)

    address=data.get("address")
    print(address.get("country"))

    links=data.get("links")
    print(links[0])
    print(links)
