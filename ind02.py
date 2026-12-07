y = int(input("Введите 1 чтобы добавить товар: "))
data = {}
while y == 1:
    x = input("Введите название товара и количество единиц: ").split()
    name = x[0]
    amount = int(x[1])
    data.update({name : amount})
    y = int(input("Введите 1 чтобы добавить товар: "))
print(f"Словарь (товар : количество): {data}")
k = int(input("Введите число k: "))
kdata = []
for name in data:
    if data.get(name) < k:
        kdata.append(name)
print(f"Товары количеством меньше k: {kdata}")
datamax = []
maxam = 0
for name in data:
    if data.get(name) > maxam:
        maxam = data.get(name)
        datamax = []
        datamax.append(name)
    elif data.get(name) == maxam:
        datamax.append(name)
print(f"Товар(ы) с наибольшим количеством: {datamax}")