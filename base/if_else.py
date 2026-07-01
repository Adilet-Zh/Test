# '======================Условные операторы========================='

# #bool - это тип данных, который имеет только 2 значения: True, False

# print(12>3 and 34<6) #False
# print(20>=2 and 0<=12) #True


# or

# print(23<100 or 12>=13)

# not True #False
# not False #True

# print(not 12>13) #True
# print(not 100==1000)


# a=12
# b=3
# print(not 12>34 and 1==a or b!=a and 100>=3 or True)
# print(not False and False or True and True or True)
# print(True and False or True and True or True)
# print(False or True or True)

a = 1
b = 2
c = 3 
# print(not a==b and 2!=b or not 23==2 or 123<=2 and b==c or not c==a)
# print(not False and False or not False or False and False or not False)
# print(True and False or True or False and False or True)
# print(False or True or False  or True)
# print(True)

# print(not 12 == 3 and 34 != 34 or not 12 > 2 and 100 == 100 and 20>10 or not 20 <= 1 and not 12 == 4)
# print(not 12==3 and 34!=34 or not 12>2 and 100==100 and 20>10 or not 20<=1 and not 12==4)
# print(not False and False or not True and True and True or not False and not False)
# print(True and False or False and True and True or True and True)
# print(False or False or True)
# print(True)


# weather = input('Введите погоду: ')
# if weather == 'дождь': 
#     print('Возьми зонт')
# elif weather == 'снег':
#     print('Возьми шарф')
# elif weather == 'солнце':
#     print('Возьми солнцезащитные очки')
# else:
#     print('Останься дома')

# print('Конец')

# num1 = int(input('Enter 1st number: '))
# num2 = int(input('Enter 2nd number: '))
# oper = input('Enter operation(+,-,/,*): ')
# if oper == '+':
#     print(num1+num2)
# elif oper == '-':
#     print(num1-num2)
# elif oper == '/':
#     print(num1/num2)
# elif oper == '*':
#     print(num1*num2)
# else:
#     print('Error')


# num1 = input('Enter 1st number: ')
# num2 = input('Enter 2nd number: ')
# oper = input('Enter operation(+,-,/,*): ')

# if num1.isdigit() and num2.isdigit():
#     num1=int(num1)
#     num2=int(num2)
#     if oper == '+':
#         print(num1+num2)
#     elif oper == '-':
#         print(num1-num2)
#     elif oper == '/':
#         if num2 == 0:
#             print('Делить на 0 нельзя!')
#         else:
#             print(num1/num2)
#     elif oper == '*':
#         print(num1*num2)
#     else:
#         print('Error')
# else:
#     print('Ты ввел не числа!')

# num1=int(input('Введите номер месяца: '))
# if num1 >=13:
#     print('Такого месяца не существует!')
# elif num1 in (12,1,2):
#     print('Зима')
# elif num1 in (3,4,5):
#     print('Весна')
# elif num1 in (6,7,8):
#     print('Лето')
# else:
#     print('Осень')


# mark = int(input('Введите оценку: '))
# if mark in (1,2):
#     print('Плохо')
# elif mark == 3:
#     print('Удовлетворительно') 
# elif mark == 4:
#     print('Хорошо')
# elif mark == 5:
#     print('Отлично')
# else:
#     print('Такой оценки нет!')


# num1 = int(input('Введите число: '))
# if num1%3==0 and num1%5==0:
#     print('FizzBuzz')
# elif num1%3==0:
#     print('Fizz')
# elif num1%5==0:
#     print('Buzz')
# else:
#     print(num1)
    


# num1 = int(input('Введите число: '))
# if not num1%3 and not num1%5:
#     print('FizzBuzz')
# elif not num1%3:
#     print('Fizz')
# elif not num1%5:
#     print('Buzz')
# else:
#     print(num1)


# num1 = int(input('Введите число: '))
# if num1%2 == 1:
#     print('Нечетное')
# elif num1%2==0:
#     print('Четное')
# else:
#     print(num1)

# num1 = int(input('Введите число: '))
# if not num1%2:
#     print('Четное')
# if num1%2:
#     print('Нечетное')


# x1 = int(input('Введите строку где распологается ладья (цифру): '))
# y1 = input('Введите столбец где распологается ладья (букву): ')
# x2 = int(input('Введите строку куда идет ладья(цифру): '))
# y2 = input('Введите столбец куда идет ладья(бкуву): ')

# if x1 in (1,2,3,4,5,6,7,8) and x2 in (1,2,3,4,5,6,7,8) and y1 in 'abcdefgh' and y2 in ('abcdefgh'): 
#     if x1 == x2 and not y1==y2:
#         print('Такой ход возможен')
#     elif x1!=x2 and y1==y2:
#         print('Такой ход возможен')
#     else:
#         print('Такой ход невозможен')
# else:
#     print('Error')


# x1 = int(input('Введите строку где распологается ладья (цифру): '))
# y1 = input('Введите столбец где распологается ладья (букву): ')
# x2 = int(input('Введите строку куда идет ладья(цифру): '))
# y2 = input('Введите столбец куда идет ладья(бкуву): ')

# if x1==x2 or y1==y2:
#     print('Так можно ходить')
# else:
#     print('Так нельзя ходить')

# тернарный оператор - это условие в одну строчку


# num1 = 23
# res = 'Положительно' if num1>0 else 'Отрицательно'
# print(res)

