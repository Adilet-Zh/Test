# file = open('data.txt', 'r')
# res = file.read()
# print(res)



# with open('test.txt','r') as file:
#     # res = len(file.read())
#     list1 = list(file.readlines)
#     print(list1)

# count = 0
# count1 = 0
# with open('test.txt','r') as file:
#     text = file.read()
#     for i in text:
#         count += 1
#         res = count
#     text1 = file.readlines()
#     for e in text1:
#         print(text1)
# # print(res)

# with open('test.txt','r') as file:
#     print(len(file.read()))
#     file.seek(0)
#     for i in file.readlines():
#         print(len(i))
    

# Посчитайте сколько гласных и согласных букв во всем файле
# Сколько гласных и согласных на каждой строке   
# Сколько цифр встречается в файле

# count  = 0
# count1 = 0
# count2 = 0
# with open('test.txt','r') as file:
#     vowels = "aeiou"
#     consonants = "bcdfghjklmnpqrstvwxyz"
#     for i in file.read():
#         if i.isalpha:
#             count += 1
#     file.seek(0)
#     for e in file.readlines():
#         if e in vowels and consonants:
#             count1 += 1
#     file.seek(0)
#     num = file.read()
#     for a in num:
#         if a.isdigit:
#             count2 +=1
# print(count)
# print(count1)
# print(count2)


# vowels = "aeioyu"
# consonants = "bcdfghjklmnpqrstvwxz"
# with open('test.txt', 'r') as file:
#     data = file.read()
#     count_v = 0
#     count_sogl = 0
#     count_cifr = 0
#     for i in data:
#         if i in vowels:
#             count_v += 1
#         elif i in consonants:
#             count_sogl += 1
#         elif i.isdigit():
#             count_cifr += 1
#     print(count_cifr)
#     print(count_v)
#     print(count_sogl)

#     file.seek(0)

#     for a in file.readlines():
#         count_v = 0
#         count_sogl = 0
#         for j in a:
#             if j in vowels:
#                 count_v+=1
#             elif j in consonants:
#                 count_sogl+=1
#         print(count_sogl)
#         print(count_v)
