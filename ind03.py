y = int(input("Введите 1 чтобы добавить информацию: "))
alldata = []
while y == 1:
    name = input("Введите фамилию: ")
    phone = input("Введите номер телефона: ")
    x = input("Введите дату (ДД.ММ.ГГГГ): ").split(sep=".")
    birthdate = [int(x[0]), int(x[1]), int(x[2])]
    data = {"name" : name, "phone" : phone, "birth date" : birthdate}
    alldata.append(data)
    y = int(input("Введите 1 чтобы добавить информацию: "))
alldata.sort(key=lambda z: (z["birth date"][2], z["birth date"][1], z["birth date"][0]))
print(f"Записи упорядоченные по дате рождения: {alldata}")
find = input("Введите нужный номер телефона: ")
selected = [
    data for data in alldata
    if data["phone"] == find
]
if not selected:
    print("Записи с таким номером нет")
else:
    for data in selected:
        print(f"Запись с нужным номером: {data}")
