print("Задание 1")
a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

print([i for i in a if i < 5])

print("Задание 2")
a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]
b = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]

print([i for i in a if i in b])


print("Задание 3")
a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

a.sort()
print(a)
a.sort(reverse= True)
print(a)

print("Задание 4")

dict1 = {'a':32, 'b':'ball', 'c': 100, 'd': 'dress'}
dict2 = {'a':50, 'b': 85, 1:59, 3:'76'}
def con_dict(a:dict, b:dict):
    res = dict()
    for i in set(list(a.keys()) + list(b.keys())):
        if i in a and i in b:
            res[i] = [a[i], b[i]]
        elif i in a:
            res[i] = a[i]
        elif i in b:
            res[i] = b[i]

    return res

print(con_dict(dict1, dict2))

print("Задание 5")
import heapq

my_dict = {'a':500,'b':5874, 'c':560, 'd':400, 'e':5874, 'f':20}

res = heapq.nlargest(3, my_dict.items(), key=lambda x: x[1])
print(res)

print("Задание 6")
def to_base(n: int, base: int) -> str:
    if base < 2 or base > 16:
        raise ValueError("База должна быть от 2 до 16")
    digits = "0123456789ABCDEF"
    if n == 0:
        return "0"
    result = []
    sign = ""
    if n < 0:
        sign = "-"
        n = -n
    while n > 0:
        n, r = divmod(n, base)# [дел, отс]
        result.append(digits[r])

    return sign + "".join(reversed(result))
print(to_base(255, 2))  # '11111111'
print(to_base(255, 8))  # '377'
print(to_base(255, 16))  # 'FF'
print(to_base(-255, 16))  # '-FF'

print("Задание 7")

n = 4
#n = int(input())
def PrintPasTriangle(rows):
    row = [1]
    for i in range(rows):
        print(' '*(rows - i),*row)
        row = [sum(x) for x in zip([0] + row, row + [0])]
PrintPasTriangle(n)

print("Задание 8")

#str1 = input("Введите строку: ")
str1 = 'шалаш'

print("Строка поллиндром" if str1 == str1[::-1] else "Строка не поллиндром")


print("Задание 9")

time = 1000000;

print( ((time//60) // 60) // 24 ,":", ((time//60) // 60) % 24 ,":", (time//60) % 60 ,":",time%60)

print("Задание 10")
nums = [int(i) for i in input("Введите последовательность разделенные запятой и пробелом: ").split(", ")]
# 32, 41, 234, 52, 12

print(list(nums))
print(tuple(nums))

print("Задание 11")

a = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

print(a[0], a[-1])

print("Задание 12")

file_name = input("Введите полное название файла: ")#file.py

print("Расширение файла:", file_name.split('.')[-1])


print("Задание 13")
n = int(input("Введите число: "))

print(n+n**2+n**3)

print("Задание 14")

dict1 = [int(i) for i in input("Введите числа списка через пробел: ").split(' ')]# 43 76 32 53 74 12 237 64 81

for i in dict1:
    if i % 2 ==0:
       print(i, end=" ")
    elif i == 237:
        break;
print()

print("Задание 15")
dict1 = [int(i) for i in input("Введите числа списка через пробел, для первого списка: ").split(' ')]# 43 52 73 12 43 74 432 7
dict2 = [int(i) for i in input("Введите числа списка через пробел, для второго списка: ").split(' ')]# 12 43 66 34 77 332

print(*[i for i in dict1 if not(i in dict2)])

print("Задание 16")

import os

path = "C:/Users/Ladov/Documents"  # укажи свою директорию
files = os.listdir(path)

print("Все элементы в папке:")
for f in files:
    print(f)

print("Задание 17")

n = 484515

print(sum(int(i) for i in str(n)))

print("Задание 18")

string1 = input("Введите строку: ")# sdfnwijvcslabcynf
char = input("Введите символ: ")
print(string1.count(char))

print("Задание 19")
a = 14
b = 413
a, b = b, a

print(a, b)

print("Задание 20")

a = [124, 30, 45, 84, 86, 90]

print(list(filter(lambda x: x % 15 == 0, a)))

print("Задание 21")

d = [43, 52, 73, 12, 43, 74, 432, 7]

if len(set(d)) == len(d):
    print("Все числа уникальны")
else: print("Не все числа уникальны")


print("Уникальные числа", set(d))


print("Задание 22")

#мама мыла раму мама гуляла замечательно-прекраснейший

string1 = input("Введите строку: ").split(" ")

print(max(string1, key = lambda x: string1.count(x)))
print(max(string1, key = lambda x: len(x)))
