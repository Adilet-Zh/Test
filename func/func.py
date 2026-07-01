# def  my_sum():
#     print(23+45)

# my_sum()
# my_sum()
# my_sum()
# my_sum()
# my_sum()
# my_sum()

# def inf_loop():
#     while True:
#         print(0)

# inf_loop()

# def my_sum(num1,num2): #num1,num2 -> параметры(переменные которые используются внутри функции)

#     res = num1+num2
#     print(res)


# my_sum(12,30) # 12,30 -> аргуметны (значения, которые полетят в параметры)
# my_sum(10,34) 
# my_sum(23,65)


# def calc(num1,num2,oper):
#     if oper == "+":
#         print(num1+num2)
#     elif oper == "-":
#         print(num1-num2)
#     elif oper == "*":
#         print(num1*num2)
#     elif oper == "/":
#         print(num1/num2)

# calc(12,45,"-")
# calc(100,300,'+')
# calc(23,123,'*')

# while True:
#     a = int(input('Введите первое число: '))
#     b = int(input('Введите второе число: '))
#     c = input('Введите операцию: ')
#     calc(a,b,c)

# def fucn():
#     print('hi')



# def func2():
#     return 'hi'
# msg = func2()
# print(msg)


# def read_file(file):
#     with open('db.txt','r',encoding='utf-8') as f:
#         data = f.readlines()
#     return data



# def convert(list_users):
#     users = []
#     for user in list_users:
#         name,age,salary = user.split(', ')
#         users.append({'name':name,'age':age,'salary':int(salary.replace('/n',''))})
#     return users


# def clear(data):
#     data2 = []
#     for user in data:
#         if user ['age'] != '':
#             user['age'] = int(user['age'])
#             data2.append(user)
#     return data2

# def data_analytics(users):
#     name = users[0]['name']
#     age = users[0]['age']
#     for user in users:
#         if user['age'] > age:
#             age = user['age'] 
#             name = user['name']
#     print(name,age)


# file_name = 'db.txt'
# users = read_file(file_name)
# users2 = convert(users)
# users3 = clear(users2)
# data_analytics(users3)

# clear_data = clear()


# def func(a,b,*args,**kwargs):
#     return f'{a},{b} - значения обязательных параметров a и b \n{args} - значения необязательного параметра args\n{kwargs} - значения необязательного параметра kwargs'


# print(func(12,5,12,4,2,3,7,8, name='Sultan',age = 23, salary = 1000000))



# def func(a,b,c,d,e=10,*args,**kwargs):
#     print(a,b,c,d)
#     print(e)
#     print(args)
#     print(kwargs)


# func(3,3,3,3,name = 'Tima',age=30)










# def read_file(file):
#     with open(file,'r',encoding='utf-8') as f:
#         data = f.readlines()
#     return data

# def convert(list_users):
#     list1 = []
#     list_users.pop(0)
#     for user in list_users:
#         passengerid,pclass,age,sex = user.split(',')
#         list1.append({'passengerid':int(passengerid),'pclass':int(pclass),'age':age,'sex':sex.replace('\n','')})
#     return list1

# def int1(users):
#     for user in users:
#         if user['age'].isdigit():
#             user['age'] = int(user['age'])
#     return users

# def sexx(users):
#     male = 0
#     female = 0
#     for user in users:
#         if user['sex'] == 'male':
#             male += 1
#         else:
#             female +=1
#     print(f'Кол-во мужчин: {male}\nКол-во женщин: {female}\nПроцентное соотношение: {male/100*100}% на {female/100*100}%')

# def diff(users):
#     older = 0
#     younger = 0
#     withoutage = 0
#     age = 0
#     for user in users:
#         if user['age'] == ' ':
#             withoutage += 1
#         elif user['age'] >=28:
#             older += 1
#         elif user['age'] <=18:
#             younger += 1
#         elif user['age']>age:
#             age = user['age']
#     print(f'Люди старше 28: {older}\nЛюди младше 18: {younger}\nЛюди без возраста: {withoutage}')
#     if older>younger:
#         print('Старше 28 больше, чем  младше 18')
#     elif younger>older:
#         print('Младше 18 больше, чем старше 28')
#     else:
#         print('Количество одинаковое')



# file_name = 'titanic_simple_int_age.txt'
# users = read_file(file_name)
# users1 = convert(users)
# users2 = int1(users1)
# diff(users2)
# sexx(users2)
# print(users2)


# Задание 1
# Напишите функцию average(numbers),
# которая принимает список чисел
# и возвращает их среднее арифметическое.

# Пример:
# average([10, 20, 30, 40])
# Результат: 25.0

# def average(numbers):
#     total_num = sum(numbers)
#     count_num = len(numbers)
#     return total_num/count_num
# numb1 = 1,2,3,4,5,6
# res = average(numb1)
# print(res)




# Задание 2
# Напишите функцию analyze(numbers),
# которая возвращает:
# 1) минимальное значение списка,
# 2) максимальное значение списка,
# 3) среднее арифметическое списка.
#
# Пример:
# analyze([5, 2, 8, 1, 9])
# Результат: (1, 9, 5.0)

# def analyze(numbers):
#     total_num = sum(numbers)
#     count_num = len(numbers)
#     return min(numbers),max(numbers),total_num/count_num
# numb1 = 1,2,3,4,5,6
# res = analyze(numb1)
# print(res)



# Задание 3
# Напишите функцию frequency(lst),
# которая подсчитывает количество
# вхождений каждого элемента в списке.
#
# Пример:
# frequency(['a', 'b', 'a', 'c', 'b', 'a'])
# Результат:
# {'a': 3, 'b': 2, 'c': 1}

# def frequency(lst):
#     freq = {}
#     for i in lst:
#         if i in freq:
#             freq[i]+=1
#         else:
#             freq[i] = 1
#     return freq

# res = frequency(['a', 'b', 'a', 'c', 'b', 'a'])
# print(res)
