# # Задание №1 ВОЗРАСТ ЧЕРЕЗ 5 ЛЕТ
# name = input('Введите имя: ')
# age = int(input('Введите возраст: '))
# print(f'{name}, через 5 лет тебе будет {age+5} лет.')

# name = input('Введите имя: ')
# age=input('Введите возраст: ')
# age2=int(age)+5
# print(name+',через 5 лет тебе будет '+str(age2) + ' лет.')

# name = input('Введите имя: ')
# age = int(input('Введите возраст: '))
# age2 = 5
# print (name + ', через 5 лет тебе будет ' + str(age+age2) + ' лет')

# # Задание №2 ПЛОЩАДЬ И ПЕРИМЕТР ПРЯМОУГОЛЬНИКА
# length = int(input('Введите длину: '))
# width = int(input('Введите ширину: '))
# print (f'Площадь: {length*width}')
# print (f'Периметр: {2*(length+width)}')

# d = int(input('Введите длину: '))
# s = int(input('Введите ширину: '))
# S = d*s
# P = 2*(d+s)
# print('Площадь: ', S)
# print('Периметр: ', P)

# # Задание №3 КОНВЕРТЕР МИНУТ
# time = int(input('Введите количество минут: '))
# print (f'Это {time//60} часа/ов и {time%60} минут')

# time = int(input('Введите количество минут: '))
# a = time//60
# b = time%60
# print ('Это ', a , ' часов и ' , b, ' минут.')

# # Задание №4 СТОИМОСТЬ ПОКУПКИ
# product = input('Введите товар: ')
# price = int(input('Введите цену: '))
# quantity = int(input('Введите количество: '))
# print (f'Вы купили {product} на сумму {price*quantity} сом')

# product = input('Введите товар: ')
# price = int(input('Введите цену: '))
# quantity = int(input('Введите количество: '))
# sales = price*quantity
# print ('Вы купили ' + product + ' на сумму ' + str(sales) + ' сом')

# # Задание №5 ДЕЛЕНИЕ ДЕНЕГ МЕЖДУ ДРУЗЬЯМИ
# total = int(input('Введите сумму денег: ')) 
# quantity_friends = int(input('Введите количество друзей: '))
# print (f'Каждый получит: {total//quantity_friends}')
# print (f'Останется: {total%quantity_friends}')

# total = int(input('Введите сумму денег: '))
# quantity = int(input('Введите количество людей: '))
# print ('Каждый получит: '+  str(total//quantity))
# print ('Остаток: '+ str(total%quantity))

#KPI 16.05

# 1
# Пользователь вводит слово.
# Выведи:
# - первые 3 символа
# - последние 2 символа
# - строку наоборот с помощью среза

# str1 = input('Напиши слово: ')
# print(str1[:3])
# print(str1[-2:])
# print(str1[::-1])

# 2
# Дана строка:
# text = "programming"
# Выведи каждый второй символ через срез.

# text = 'programming'
# print(text[::2])

# 3
# Пользователь вводит имя.
# Выведи строку через f-string:
# "Привет, <имя>! Длина твоего имени: <длина>"

# name = input('Введи имя: ')
# print(f'Привет, {name}! Длина твоего имени: {len(name)}')

# 4
# Дана строка:
# text = "Hello Python"
# Замени "Python" на "World",
# затем выведи строку в верхнем регистре.

# text = 'Hello Python'
# text1=text.replace('Python', 'World')
# print(text1.upper())


# 5
# Пользователь вводит предложение.
# Выведи:
# - всё предложение в lower()
# - всё предложение в upper()
# - результат capitalize()
# str1 = input('Введите предложение: ')
# print(str1.lower())
# print(str1.upper())
# print(str1.capitalize())

# 6
# Дана строка:
# text = "banana apple banana orange banana"
# Посчитай, сколько раз встречается слово "banana".

# text = 'banana apple banana orange banana'
# print(text.count('banana'))

# 7
# Пользователь вводит слово.
# Проверь:
# - islower()
# - isupper()
# Затем выведи слово через title().

# str1 = input('Введите слово: ')
# print(str1.islower())
# print(str1.isupper())
# print(str1.title())


# 8
# Дана строка:
# text = "abcdefg"
# Выведи:
# - символ с индексом 2
# - срез от 1 до 5
# - срез через один символ

# text = 'abcdefg'
# print(text[2])
# print(text[1:5])
# print(text[::2])



# 9
# Пользователь вводит своё имя и город.
# Выведи:
# "Меня зовут <имя>, я живу в городе <город>"

# name = input('Введи свое имя: ')
# city = input('Введи свой город: ')
# print(f'Меня зовут {name}, я живу в городе {city}')



# 10
# Дана строка:
# text = "Python Programming"
# Найди индекс буквы "P"
# и индекс слова "Programming".

# text = 'Python Programming'
# print(text.index('P'))
# print(text.index('Programming'))




# 11
# Пользователь вводит строку.
# Выведи:
# - первые 5 символов
# - последние 5 символов
# - строку наоборот

# str1 = input('Введите что-то: ')
# print(str1[:5])
# print(str1[-5:])
# print(str1[::-1])

# 12
# Пользователь вводит два числа.
# Выведи:
# - сумму
# - разность
# - произведение
# - деление
# - остаток от деления

# int1 = int(input('Введите первое число: '))
# int2 = int(input('Введите второе число: '))
# print(f'Сумма: {int1+int2}')
# print(f'Разность: {int1-int2}')
# print(f'Произведение: {int1*int2}')
# print(f'Деление: {int1/int2}')
# print(f'Остаток от деления: {int1%int2}')



# 13
# Дана строка:
# text = "hello world"
# Сделай каждое слово с большой буквы,
# затем замени "world" на "python".

# text = 'hello world'
# text1 = text.title().replace('World','Python')
# print(text1)



# 14
# Пользователь вводит слово.
# Выведи:
# - длину слова
# - первый символ
# - последний символ
# - слово в верхнем регистре

# str1 = input('Введите слово: ')
# print(len(str1))
# print(str1[:1])
# print(str1[-1:])
# print(str1.capitalize())

# 15
# Создай строку с \n так,
# чтобы текст выводился на 3 разных строках.

# str1 = 'Sultan\nAdilet\nBektur'
# print(str1)

# 16
# Дана строка:
# text = "0123456789"
# Выведи:
# - первые 5 символов
# - последние 3 символа
# - символы с 2 по 7
# - строку через один символ

# text = '0123456789'
# print(text[:5])
# print(text[-3:])
# print(text[2:8])
# print(text[::2])

# 17
# Пользователь вводит предложение.
# Замени все пробелы на "-" через replace().
# str1 = input('Введите предлоежние: ')
# print(str1.replace(' ','-'))

# 18
# Дана строка:
# text = "PYTHON"
# Проверь:
# - isupper()
# - islower()
# Затем переведи строку в lower().

# text='PYTHON'
# print(text.isupper())
# print(text.islower())
# print(text.lower())

# 19
# Пользователь вводит слово.
# Выведи слово наоборот через срез.
# str1 = input('Введите слово: ')
# print(str1[::-1])

# 20
# Дана строка:
# text = "abracadabra"
# Найди:
# - сколько букв "a"
# - индекс первой буквы "d"
# - срез от 3 до 8

# text = 'abracadabra'
# print(text.count('a'))
# print(text.index('d'))
# print(text[3:8])

# text='PYTHON'
# print(text.isupper())
# print(text.islower())
# print(text.lower())

# text = 'abracadabra'
# print(text.count('a'))
# print(text.index('d'))
# print(text[3:8])


# 1
# Пользователь вводит число.
# Выведите "Положительное", если число больше 0,
# иначе выведите "Не положительное".

# num1 = int(input('Введите число: '))
# res = 'Положительное' if num1>0 else 'Не положительное'
# print(res)

# 2
# Пользователь вводит два числа.
# Выведите большее из них.
# num1 = int(input('Введите первое число: '))
# num2 = int(input('Введите второе число: '))
# if num1 > num2:
#     print(num1)
# else:
#     print(num2)

# 3
# Пользователь вводит возраст.
# Если возраст >= 18, вывести "Доступ разрешён",
# иначе вывести "Доступ запрещён".
# age = int(input('Введите возраст: '))
# if age>=18:
#     print('Доступ разрешен')
# else:
#     print('Доступ запрещен')



# 4
# Пользователь вводит строку.
# Проверьте, начинается ли строка с буквы "A"
# str1 = input('Введите строку: ')
# print(str1[0]=='A')

# 5
# Пользователь вводит пароль.
# Если длина пароля меньше 8 символов,
# вывести "Слабый пароль".

# password = input('Введите пароль: ')
# if len(password)<8:
#     print('Слабый пароль')
# else:
#     print('Принято')


# 6
# Пользователь вводит строку.
# Если в строке есть пробел,
# вывести "Есть пробел".

# str1 = input('Введите строку: ')
# if str1.count(' ')>0:
#     print('Есть пробел')
# else:
#     print('Пробела нет')


# 7
# Пользователь вводит число.
# Проверить, делится ли число одновременно на 3 и на 5.

# num1 = int(input('Введите число: '))
# print(num1%3==0 and num1%5==0)


# 8
# Пользователь вводит логин и пароль.
# Если логин == "admin" и пароль == "12345",
# вывести "Успех".


# 9
# Пользователь вводит слово.
# Если слово написано полностью в верхнем регистре,
# вывести "Upper".

# 10
# Пользователь вводит три числа.
# Выведите наименьшее число.

# 11
# Пользователь вводит строку.
# Если длина строки чётная,
# вывести "Чётная длина".

# 12
# Пользователь вводит список чисел через пробел.
# Выведите количество элементов списка.

# 13
# Пользователь вводит список слов через пробел.
# Если слово "python" есть в списке,
# вывести "Найдено".

# 14
# Пользователь вводит список чисел через пробел.
# Выведите первый и последний элемент списка.

# 15
# Пользователь вводит два списка через пробел.
# Объедините их в один список.

# 16
# Пользователь вводит кортеж чисел.
# Выведите максимальный элемент кортежа.

# 17
# Пользователь вводит строку.
# Замените все буквы "a" на "*".

# 18
# Пользователь вводит имя файла.
# Если строка заканчивается на ".txt",
# вывести "Текстовый файл".

# 19
# Пользователь вводит строку.
# Если строка является палиндромом,
# вывести "Палиндром".

# 20
# Пользователь вводит список чисел через пробел.
# Если в списке больше 5 элементов,
# удалить последний элемент и вывести список.




# Добавьте цикл в код калькулятор, чтобы при ошиьбках он заново запрашивал числа и операцию

# flag = True
# while flag:
#     num1 = input('Enter 1st number: ')
#     num2 = input('Enter 2nd number: ')
#     oper = input('Enter oper: ') 
#     if num1.isdigit() and num2.isdigit():
#         num1 = int(num1)
#         num2 = int(num2)
#         if oper == '+':
#             print(num1 + num2)
#             flag = False
#         elif oper == '-':
#             print(num1 - num2)
#             flag = False
#         elif oper == '*':
#             print(num1 * num2)
#             flag = False
#         elif oper == '/':
#             if num2 == 0:
#                 print('Делить на 0 нельзя!')
#             else:
#                 print(num1 / num2)
#                 flag = False
#         else:
#             print('Ошибка')
#     else:
#         print('Ты ввел не числа!')

#     print('Конец')

# У вас есть list1 = [12,34, -45, 12, 0, -22, 3, -4, -4]
# в новый list2 сохраните текстовое значение числа 
# (положительно, отрицательно, ноль)

# list1 = [12,34,-45, 12, 0, -22, 3, -4, -4]
# list2 = ['положительно','отрицательно','ноль']
# list1 = [12,34,-45, 12, 0, -22, 3, -4, -4]
# list2 = []

# for number in list1:
#     if number > 0:
#         list2.append('положительное')
#     elif number <0:
#         list2.append('отрицательное')
#     else:
#         list2.append(0)
# print(list2)

# list1 = [2,12,45,3,98,5,6,7]
# list2 = []
# for number in list1:
#     if number%2==0:
#         list2.append(number*2)
# print(list2)

 # 1. Сумма чисел
# Пользователь вводит n.
# С помощью цикла for найдите сумму чисел от 1 до n.

# num1 = int(input('Введите число n: '))
# n = 0
# for i in range(1,num1+1):
#     n+=i
# print(n)

# 2. Чётные числа
# Пользователь вводит число n.
# Выведите все чётные числа от 1 до n через пробел.
# num1 = int(input('Введите число n: '))
# for i in range(1,num1+1):
#     if i%2==0:
#         print(i, end=' ')
# num1 = int(input('Введите число n: '))
# res1 = 0
# for i in range(1,num1+1):
#     if i%2==0:
#         res += num1.split(' ')
# print(res1)

# 3. Таблица умножения
# Пользователь вводит число.
# Выведите таблицу умножения для него от 1 до 10.
# num1 = int(input('Введите число n: '))
# for i in range(1,11):
#     print(num1*i,end=' ')


# 4. Факториал
# Найдите факториал числа n с помощью цикла while.
# num1 = int(input('Введите число n: '))
# fact = 1
# i = 1
# while i<=num1:
#     fact *=i
#     i+=1
# print(fact) 

# n = 8
# count = 1
# res = 1
# while count < n+1:
#     res = res*count
#     count+=1
# print(res)

# for i in range(1,n+1):
#     res *= i
# print(res)


# 5. Подсчёт цифр
# Пользователь вводит число.
# Определите, сколько в нём цифр.
# num1 = int(input('Введите число n: '))
# count = 0
# if num1 == 0:
#     count = 1
# else:
#     while num1>0:
#         num1=num1//10
#         count+=1
# print(count)
# number = input('Введите число: ')
# # print(len(number))
# res = 0
# for i in number:
#     res += 1
# print(res)


# 6. Разворот числа
# Пользователь вводит число.
# Выведите его наоборот.
#
# Пример:
# Ввод: 1234
# Вывод: 4321

# num1 = input('Введите число n: ')
# print(int(num1[::-1]))

# num1 = input('Введите число n: ')
# print(num1[::-1])


# 7. Проверка на простое число
# Пользователь вводит число.
# Определите, является ли оно простым.

# def is_prime(n):
#     # Проверяем особые случаи
#     if n <= 1:
#         return False
#     if n == 2:
#         return True
#     if n % 2 == 0:
#         return False
    
#     # Проверяем делители от 3 до корня из n
#     for i in range(3, int(n**0.5) + 1, 2):
#         if n % i == 0:
#             return False
#     return True

# num1 = int(input('Введите число n: '))

# # Пример использования
# num = int(input("Введите число: "))
# if is_prime(num):
#     print(f"{num} — простое число")
# else:
#     print(f"{num} — не простое число")


# 8. Сумма только положительных
# Пользователь вводит числа, пока не введёт 0.
# Найдите сумму только положительных чисел.
# Отрицательные пропускайте с помощью continue.

# sum1 = 0
# while True:
#     num1 = int(input('Введите число n: '))
#     if num1<0:
#         continue
#     elif num1==0:
#         break
#     sum1+=num1
# print(sum1)
    

# 9. Поиск числа
# Дан список:
# nums = [3, 7, 2, 9, 5, 1]

# Пользователь вводит число.
# Найдите его в списке.
# Если нашли — выведите "Найдено" и остановите цикл с помощью break.
# Иначе выведите "Нет такого числа".
# nums = [3, 7, 2, 9, 5, 1]
# num1 = int(input('Введите число n: '))
# if num1 in nums:
#     print('Найдено') 
#     while num1 in nums:
#         break
# if num1 not in nums:
#     print('Такого числа нет')


# 10. Количество гласных
# Пользователь вводит строку.
# Подсчитайте количество гласных букв.

# Гласные:
# "aeiouауоыиэяюёе"

# vowels = 'aeiouауоыиэяюёе'

# str1 = input('Введите строку: ')
# count = 0
# for i in str1:
#     if i in vowels:
#         count+=1
# print(count)


# 11. Палиндром
# Пользователь вводит строку.
# Проверьте, является ли она палиндромом.
#
# Пример:
# level → палиндром
# hello → не палиндром

# str1 = input('Введите строку: ')
# if str1 == str1[::-1]:
#     print(f'{str1} - палиндром')
# else:
#     print(f'{str1} - не палиндром')


# 12. Максимум в списке
# Дан список чисел:
# nums = [4, 8, 1, 19, 3]

# Найдите максимальный элемент без функции max().

# nums = [4, 8, 1, 19, 3]
# max_num = nums[0]
# for i in nums:
#     if i > max_num:
#         max_num=i
# print(max_num)



# 13. Удаление символов
# Пользователь вводит строку.
# Выведите её без цифр.
# #
# # Пример:
# # Ввод: he110
# # Вывод: he

# str1 = input('Введите строку: ')
# int1 = ''
# for i in str1:
#     if i.isalpha():
#         int1+=i
# print(int1)

# 14. Кортеж и сумма
# Дан кортеж:
# nums = (5, 2, 8, 1, 9)
# #
# # Найдите сумму всех нечётных чисел в кортеже.

# nums = (5, 2, 8, 1, 9)
# sum_num = 0
# for i in nums:
#     if i%2==1:
#         sum_num+=i
# print(sum_num)



# 15. Игра "Угадай число"
# В программе хранится число:
# secret = 7

# Пользователь вводит числа, пока не угадает.
# #
# # Если число меньше нужного — вывести "Больше"
# # Если больше — "Меньше"
# # Если угадал — "Верно" и завершить цикл

# while True:
#     num1 = int(input('Введите число n: '))

#     secret = 7
#     if num1 == secret:
#         print('Верно')
#         break
#     elif num1>secret:
#         print('Меньше')
#     else:
#         print('Больше')

# list_1 = [[23,234,213,123], [124,2345,6543,234],[231,456,347,9875,124]]
# for i in list_1:
#     # print(i)
#     for j in i:
#         print(j, end=' ')
# list1 = [120.34,34.23,1200.34]
# list2 = [round(i) for i in list1]
# dict1 = {f'зарплата - {i}':round(i) for i in list1}
# print(dict1)

# list1 = ['hii','hello','aiacademy','hi']
# # for i in range(len(list1)):
# #     print(i)

# for i in list1:
#     if len(i)==3:
#         print(i)



# Напишите игру крестики нолики
# запросите у пользователей координаты куда хотят ставить свою фигурку
# пользователи вводят фигурки по очереди. Если у кого то три в ряд по горизонтали, вертикали
# и диагонали, то он побеждает. Если же никто не выиграл, то вывести сообщение ничья 

# a = 0,1,2
# b = 0,1,2
#user1,user_1 = a
#user2,user_2 = b




# while True:
#     pole = [[' ', ' ', ' '], 
#         [' ', ' ', ' '], 
#         [' ', ' ', ' ']
#         ]
#     x1 = int(input('Введите координату a: '))
#     x2 = int(input('Введите координату b: '))
#     o1 = int(input('Введите координату a: '))
#     o2 = int(input('Введите координату b: '))
#     pole[x1][x2] = 'x'
#     pole[o1][o2] = 0
#     if pole[0][0]==pole[0][1] and pole[0][0]==pole[0][2] != ' ':
#         print(f'Победил игрок {pole[0][0]}')
#     elif pole[1][0]==pole[1][1] and pole[1][0]==pole[1][2] != ' ':
#         print(f'Победил игрок {pole[1][0]}')
#     elif pole[2][0]==pole[2][1] and pole[2][0]==pole[2][2] != ' ':
#         print(f'Победил игрок {pole[2][0]}')
#     elif pole[0][0]==pole[1][1] and pole[0][0]==pole[2][2] != ' ':
#         print(f'Победил игрок {pole[0][0]}')
#     elif pole[2][0]==pole[1][1] and pole[2][0]==pole[0][2] != ' ':
#         print(f'Победил игрок {pole[2][0]}')
#     elif pole[0][0]==pole[1][0] and pole[0][0]==pole[2][0] != ' ':
#         print(f'Победил игрок {pole[2][0]}')
#     elif pole[0][1]==pole[1][1] and pole[0][1]==pole[2][1] != ' ':
#         print(f'Победил игрок {pole[1][1]}')
#     elif pole[0][2]==pole[1][2] and pole[0][2]==pole[2][2] != ' ':
#         print(f'Победил игрок {pole[0][2]}')

# igrok = ['x','o']
# while True:
#     pole = [[' ', ' ', ' '], 
#         [' ', ' ', ' '], 
#         [' ', ' ', ' ']
#         ]
#     for i in pole:
#         print(i)
#     a = int(input('Введите строку (0,1,2): '))
#     b = int(input('Введите строку (0,1,2): '))
    


# 1
# Пользователь вводит число.
# Вывести результат: 100 / число.
# Обработать:
# - ввод букв
# - деление на ноль

# try:
#     num1 = int(input('Введите число: '))
#     res = 100/num1
#     print(f'Результат: 100/{num1}={res}')
# except ValueError:
#     print('Введите число!')
# except ZeroDivisionError:
#     print('На ноль делить нельзя!')


# 2
# Пользователь вводит два числа.
# Вывести их сумму.
# Если введены не числа — вывести ошибку.
# try: 
#     num1 = int(input('Введите первое число: '))
#     num2 = int(input('Введите второе число: '))
#     print(f'Сумма: {num1+num2}')
# except ValueError:
#     print('Вы ввели не числа!')

#     # 3
# # Дан список:
# # nums = [10, 20, 30]
# # Пользователь вводит индекс.
# # Вывести элемент списка.
# # Обработать ошибку выхода за границы списка.
# nums = [10, 20, 30]
# try:
#     ind1 = int(input('Введите индекс: '))
#     print(nums[ind1])
# except IndexError:
#     print('Такого индекса нет!')

    # 4
# Дан словарь:
# user = {"name": "Tom", "age": 18}
# Пользователь вводит ключ.
# Вывести значение по ключу.
# Если ключа нет — вывести ошибку.
# user = {"name": "Tom", "age": 18}
# try:
#     k1 = input('Введите ключ: ')
#     print(user[k1])
# except KeyError:
#     print('Такого ключа нет!')


#     # 5
# # Пользователь вводит число.
# # Преобразовать его в int.
# # Если ввод неправильный — вывести сообщение:
# # "Это не число"
# num1 = input('Введите число: ')
# try:
#     print(int(num1))
# except ValueError:
#     print('Это не число!')

    # 6
# Пользователь вводит два числа.
# Разделить первое на второе.
# Использовать try-except-else.

# try:
#     num1 = int(input('Введите первое число: '))
#     num2 = int(input('Введите второе число: '))
# except ValueError:
#     print('Вы ввели не число!')
# except ZeroDivisionError:
#     print('На ноль делить нельзя!')
# else:
#     print(f'Деление {num1} на {num2} = {num1/num2}')

    # 7
# Пользователь вводит возраст.
# Если возраст меньше 0 —
# вызвать ошибку через:
# raise ValueError("Возраст не может быть отрицательным")

# try: 
#     age = int(input('Введите свой возраст: '))
#     if age<=0:
#         raise ValueError
# except ValueError:
#     print('Возраст не может быть отрицательным')
# else:
#     print(age)

    # 8
# Пользователь вводит число.
# Пока не введёт число правильно —
# программа должна просить ввод снова.


# while True:
#     try:
#         num1 = int(input('Введите число: '))
#     except ValueError:
#         print('Введите число!')
#     else:
#         print(num1)
#         break

# 9
# Создать калькулятор:
# +  -  *  
# Обработать:
# - неверные числа
# - деление на ноль
# - неправильную операцию

# try:
#     num1 = int(input('Введите первое число: '))
#     num2 = int(input('Введите второе число: '))
#     oper = input('Введите операцию: ')
#     if oper == '*':
#         print(f'{num1}*{num2} = {num1*num2}')
#     elif oper == '/':
#         print(f'{num1}/{num2} = {num1/num2}')
#     elif oper == '+':
#         print(f'{num1}+{num2} = {num1+num2}')
#     elif oper == '-':
#         print(f'{num1}-{num2} = {num1-num2}')
#         if oper!='/' or oper!='+' or oper!='-' or oper!='*':
#             raise Exception
# except ValueError:
#     print('Введите число!')
# except ZeroDivisionError:
#     print('На ноль делить нельзя!')
# except Exception:
#     print('Такой операции нет!')

# 10
# Дан список:
# fruits = ["apple", "banana", "orange"]
# Пользователь вводит индекс.
# Вывести фрукт.
# Обработать IndexError.


# try:
#     fruits = ["apple", "banana", "orange"]
#     ind1 = int(input('Введите индекс: '))
#     print(fruits[ind1])
# except IndexError:
#     print('Такого индекса не существует!')

# 11
# Обработать сразу несколько ошибок:
# # ValueError и ZeroDivisionError
# num1 = 500
# try:
#     num2 = input('Введите число: ')
#     print(f'{num1}/{int(num2)} = {num1/int(num2)}')
# except ValueError:
#     print('Введите число!')
# except ZeroDivisionError:
#     print('На ноль делить нельзя!')

#     # 12
# # Пользователь вводит число.
# # Если число отрицательное —
# # вызвать ошибку через:
# # raise ValueError("Число отрицательное")

# try: 
#     num1 = int(input('Введите число: '))
#     if num1 < 0:
#         raise ValueError
# except ValueError:
#     print('Число отрицательное!')
# else:
#     print(num1)

    # 13
# Пользователь вводит пароль.
# Если пароль короче 6 символов —
# вызвать ошибку:
# raise ValueError("Пароль слишком короткий")
# try:
#     pass1 = input('Введите пароль: ')
#     if len(pass1)<6:
#         raise ValueError
# except ValueError:
#     print('Пароль не может быть меньше 6 символов!')
# else:
#     print('Молодец!')

#     # 14
# # Дан список:
# # numbers = [1, 2, 5]
# # Пользователь вводит индекс.
# # Затем программа делит 10 на элемент списка.
# # Обработать все возможные ошибки.
# numbers = [1, 2, 5]
# try:
#     ind1 = int(input('Введите индекс: '))
#     print(f'{numbers[ind1]/10}')
# except ValueError:
#     print('Введите число!')
# except IndexError:
#     print('Такого индекса не существует!')
# except Exception as e:
#     print(f'Произошла ошибка: {e}')

#     # 15
# # Пользователь вводит число.
# # Если число больше 100 —
# # вызвать ошибку:
# # raise ValueError("Число слишком большое")

# try:
#     num1 = int(input('Введите число: '))
#     if num1>100:
#         raise ValueError
# except ValueError:
#     print('Число слишком большое')
# else:
#     print('Красавчик')







# 1. Напишите функцию cube(num),
# которая возвращает куб числа.

# def cube(num1):
#     return num1**3

# num1 = int(input('Введите число: '))
# res = cube(num1)
# print(res)

# 2. Напишите функцию difference(a, b),
# которая возвращает разность двух чисел.

# def difference(a,b):
#     return a-b

# a = int(input('Введите первое число: '))
# b = int(input('Введите второе число: '))
# res = difference(a,b)
# print(f'Разность a и b: {res}')


# 3. Напишите функцию multiply_three(a, b, c),
# которая возвращает произведение трёх чисел.
# def multiply_three(a, b, c):
#     return a*b*c

# a = int(input('Введите первое число: '))
# b = int(input('Введите второе число: '))
# c = int(input('Введите третье число: '))
# res = multiply_three(a,b,c)
# print(f'Произведение a,b и c = {res}')


# 4. Напишите функцию is_divisible(a, b),
# которая возвращает True,
# если число a делится на b без остатка.
# def is_divisible(a,b):
#     if a%b==0:
#         return True
# a = int(input('Введите первое число: '))
# b = int(input('Введите второе число: '))
# res = is_divisible(a,b)
# print(res)


# 5. Напишите функцию get_middle_char(text),
# которая возвращает средний символ строки.
# def get_middle_char(text):
#     length = len(text)
#     if length%2==0:
#         return text[length//2-1]+text[length//2]
#     elif length%2==1:
#         return text[length//2]
    
# text1 = input('Введите строку: ')
# res = get_middle_char(text1)
# print(res)



# 6. Напишите функцию count_spaces(text),
# которая считает количество пробелов в строке.
# def count_spaces(text):
#     count = 0
#     for i in text:
#         if i in " ":
#             count+=1
#     return count

# text1 = input('Введите строку: ')
# res = count_spaces(text1)
# print(res)

# 7. Напишите функцию get_initial(name),
# которая возвращает первую букву имени.
# def get_initial(name):
#     return name[0]

# name = input('Введите имя: ')
# res = get_initial(name)
# print(res)



# 8. Напишите функцию larger_string(str1, str2),
# которая возвращает более длинную строку.
# def larger_string(str1, str2):
#     t1 = len(str1)
#     t2 = len(str2)
#     if t1>t2:
#         return str1
#     else:
#         return str2
    
# str1 = input('Введите первую строку: ')
# str2 = input('Введите вторую строку: ')
# res = larger_string(str1,str2)
# print(res)


# 9. Напишите функцию remove_last_char(text),
# которая возвращает строку без последнего символа.
# def remove_last_char(text):
#     text1 = text[:-1]
#     return text1

# str1 = input('Введите стркоу: ')
# res = remove_last_char(str1)
# print(res)



# 10. Напишите функцию count_words(text),
# которая возвращает количество слов в строке.
# def count_words(text):
#     return len(text.split())

# text = input('Введите строку: ')
# res = count_words(text)
# print(res)

# 11. Напишите функцию list_length(items),
# которая возвращает количество элементов списка.

# 12. Напишите функцию first_element(items),
# которая возвращает первый элемент списка.

# 13. Напишите функцию last_element(items),
# которая возвращает последний элемент списка.

# 14. Напишите функцию count_negative(numbers),
# которая считает количество отрицательных чисел в списке.

# 15. Напишите функцию user_data(name, age, city),
# которая возвращает строку с информацией
# о пользователе.