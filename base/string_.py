# index - это номер у элемента в последовательности 

# #       1 2 3 4 5 6 7 8 9 10
# text = 'h e l l o   w o r l d'
# #    -11-10-9-8-7-6-5-4-3-2-1


# text ='hello world'
# # print(text[-1])

# # # Срез [start,end,step] - это часть строки
# # print (text[:5])

# # hello world -> world hello

# print(text[6:] + ' ' + text[:5])

# name = input('Введите имя: ')
# age = int(input('Введите возраст: '))
# text = f'{name}, через 5 лет тебе будет {age+5} лет'
# print(text)

# Экранирование в строках

'\n'
# # \n - команда для переноса строки, который идет после нее
# print('hello world \nSultan')

'\t'
# \t - командв для добавления табуляции (отступ который состоит из 4 пробелов)

# print('hello world\n\tSultan')

# text = 'hello'
# print(text.upper()) 

# print(text.isupper())

# str1 = 'hello world'
# print(str1.upper())  # hello -> HELLO

# str1 = 'HELLO'
# print (str1.lower()) # HELLO -> hello

# str1 = 'HElLo' 
# print(str1.swapcase()) #HElLo -> heLlO (свапает регистр)

# str1 = 'Hello'
# print (str1.replace('e','a')); # Меняет значение, что менять = на что менять

# True False

# str1 = 'hello world'
# print(str1.islower())
# print(str1.isupper())

# str1 = input('Введите что-то: ') #'15Sultan','sultan@gmail.com'
# print(str1.isalpha()) #False, #False
# print(str1.isdigit()) # False, #False
# print(str1.isalnum()) #True, #False

# num1 = input('Введите первое число: ')
# num2 = input('Введите второе число: ')
# print(num1.isdigit)
# print(num2.isdigit)
# print(int(num1)+int(num2))

# str1 ='Hello world'
# print(str1.strip(''))
# print(str1.replace('','*'))

# print(dir(''))

# str1 = 'hello world'

# print   (str1.count(''))
# print(len(str1))

str1 = 'heLLo woRLD'
# print(str1.capitalize()) # Hello world
# print(str1.title()) # Hello World

str1 = 'hello world'
# print(str1.startswith('hello world'))
# print(str1.endswith('hello world'))

str1 = 'hello world'
# print(str1.index('l')) # Находит под каким индексом (номером) стоит значение

