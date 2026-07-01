# Комрпехеншн  - это генератор, который нам выдает послоедовательность, в компрехеншене последовательность создается при помощи цикла for в одну строчку 

# list_1 = [23,4,5,6,78,4]
# list_2 = []
# for i in list_1:
#     list_2.append(i*2)
# print(list_2)

# list_1 = [23.23,4.1,-5,6,78,4, -67.4,4]
# gen = (i*2 for i in list_1)
# # print(next(gen))


# # for i in gen:
# #     print(i, end=' ')


# print(list(gen))

# gen = [round(i) for i in list_1 if i>0]
# print(gen)

# list1 = [23,1,24,67,3,8,9]
# gen = [i for i in list1 if i%2==0]
# print(gen)


# Есть list1 = ['1','23','3','5']
# создать послдовательность list2 -> [1,23,3,5]

# list1 = ['1','23','3','5']
# list2 = [int(i) for i in list1]
# print(list2)

# list_ = [12,4,23,1,1]
# dict_copr = {i:i**2 for i in list_}
# print(dict_copr)

# Есть dict1 = {'1':'a', '2':'b','3':'c'}
# Нужно поменять ключи и значения местами, а также строки с числами поменять на тип данных int

# dict1 = {'1':'a', '2':'b','3':'c'}
# # dict2 = {'a':1,'b':2,'c':3}
# dict2 = {v:int(k) for k , v in dict1.items()}
# print(dict2)

# dict1 = {
#     'a':{
#         "Сотрудники":[
#             {"name":"Sultan", 'age':26, 'telephone_number':'123456789'},
#             {"name":'Tima', "age":30, 'telephone_number':'156242689'}
#         ], 
#         "Адрес":"Tabyshalieva 29",
#         "Зарплаты":[120000, 230000]
#         }, 
#     'b':{
#         "Сотрудники":[
#             {"name":"Nick", 'age':23, 'telephone_number':'112356789'},
#             {"name":'Artur', "age":24, 'telephone_number':'156344689'}
#         ], 
#         "Адрес":"Manasa 58",
#         "Зарплаты":[300000, 1230000]
#         }
#     }

# # из dict1 вытащите адреса компаний в новый лист
# # list1 = ["Tabyshalieva 29", "Manasa 58"]

# list1 = [v['Адрес'] for v in dict1.values()]
# print(list1)


