print("Введите первый список чисел (конец ввода - пустая строка):")
list1 = []
while True:
    line = input().strip()
    if line == "":
        break
    list1.append(int(line))

# Ввод второго списка  
print("Введите второй список чисел (конец ввода - пустая строка):")
list2 = []
while True:
    line = input().strip()
    if line == "":
        break
    list2.append(int(line))

# Находим общие числа
common_count = len(set(list1) & set(list2))
print(f"Количество чисел, содержащихся в обоих списках: {common_count}")