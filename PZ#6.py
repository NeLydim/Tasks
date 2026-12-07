#Задача номер 1

import math
x = int(input("Введите x"))
y = int(input("Введите y"))
z = int(input("Введите z"))
user_f1 = y + ((y + x) ** 2)/((y + (x ** 3)/3)) ** 2
user_f2 = math.sqrt(1 + (math.tan(z) ** 2))
f = (user_f2 ** 2) + user_f2 - user_f1

#Задача номер 2

def all_even(List):
    for num in List:
        if num % 2 != 0:
            return False
    return True
Massive = [
    [1, 2, 3, 4, 5, 6, 7, 8],
    [1, 3, 5, 7, 9, 11, 13],
    [0, 2, 4, 6, 8, 12, 8],
    [18, 12, 12242, 2, 2],
]
count = 0
for row in Massive:
    if all_even(row):
        count += 1
print(count)

#Задача номер 3

def all_even_positive(List2):
    count = 0
    for num1 in List2:
        if num1 > 0 and num1 % 2 == 0:
            count += 1
    return count
rows = int(input("Введите кол-во строк массива"))
Massive = []
for i in range(rows):
    row = list(map(int, input(f'Введите элементы {i + 1}-й строки через пробел').split(' ')))
    Massive.append(row)
max_count = -1
best_row = []
best_row_index = -1
for i in range(len(Massive)):
    count = all_even_positive(Massive[i])
    if count > max_count:
        max_count = count
        best_row = Massive[i]
        best_row_index = i + 1
print("Строчка с максимальным количеством четных чисел > 0:", best_row_index, '->', best_row)
print("Количество чисел в ней:", max_count)

#Задача номер 4

import random
def list_xD(List3):
    for i in range(len(List3)):
        if List3[i] % 2 == 0:
            List3[i] = List3[i] / 2
        else:
            List3[i] = List3[i] * 5
rows = 10
collums = 10
Massive = [[random.randint(1, 86) for _ in range(rows)] for _ in range(collums)]
for row in Massive:
    print(*row)
for row in Massive:
    list_xD(row)
print("Выходной массив:")
for row in Massive:
    print(*row)
