# import numpy as np

# list_ = [120000,60000,45000,80000,200000]


# array_=np.array([120000,60000,45000,80000,200000])
# # print(array_)
# # print(array_.shape)
# # print(array_.size)

# array_2D = np.array([
#     [120000,3459999,123423],
#     [20000,5000,122222]
# ])

# # print(array_2D)

# array_3D = np.array([
#     [
#         [1,3,5],
#         [5,4,9],
#         [6,7,2]
#     ],
#     [
#         [1,5,2],
#         [4,5,3],
#         [6,6,3]
#     ]
#     ])

# # print(array_3D.shape)

# a1D = np.array([26,23,23,42,12,56,12,43])
# b2D = a1D.reshape(2,4)
# # print(b2D,'\n')
# c3D = a1D.reshape(2,2,2)
# # print(c3D)


# array_3D = np.array([
#     [
#         [1,3,5],
#         [5,4,9],
#         [6,7,2]
#     ],
#     [
#         [1,5,2],
#         [4,5,3],
#         [6,6,3]
#     ]
#     ])

# asd1D = array_3D.reshape(18,)
# # print(asd1D)
# asd2D = array_3D.reshape(3,6)
# # print(asd2D)

# # print(dir(array_))

# array_=np.array([120000,60000,45000,80000,200000])
# # print(array_.mean())


# array_2D = np.array([
#     [120000,3459999,123423],
#     [20000,5000,122222]
# ])

# print(array_2D.max(axis=0))   #Считает по стобцам вниз
# print(array_2D.max(axis=1))   #Считает по строкам вправо

import numpy as np
from openpyxl import load_workbook

'=============================================================================='
wb = load_workbook('123.xlsx')
ws = wb.active
products = []
for i in ws.iter_rows(values_only=True):
    products.append(i[1])
products.remove('Цена')

np1 = np.array(products)
max_price = np1.max()
min_price = np1.min()
avg_price = np1.mean()
total_price = np1.sum()
# print(max_price,min_price,avg_price,total_price)

np2_2D = np1.reshape(3,80)
max_price2d = np2_2D.sum(axis=0)

max_price_ = np1[(np1%2==0)]
min_price_ = np1[(np1%2==0)]
print(max_price_.max(),min_price_.min())


'==============================================================================='

#Фильтрация


array_1D = np.arange(5,12)
array1_2D = np.zeros([4,6])
array2_3D = np.ones([3,4,5])

array_1D = np.array([12,34,65,12,4,10,3,4,231,2])




'================================================================================'
def read_excel(file_name, sheet_name):
    wb = load_workbook(file_name)
    return wb[sheet_name]

def get_data(sheet):
    rows = sheet.iter_rows(values_only=True)
    columns_name = next(rows)
    data = []
    dict_ = {}
    for j in range(len(columns_name)):
        dict_.update({columns_name[j]:j})

    for i in rows:
        dict2 = {}
        for k,v in dict_.items():
            dict2.update({k:i[v]})
        data.append(dict2)
    return data

def analitica_price(data):
    list_price = []
    for i in data:
        list_price.append(i['Цена'])
    return list_price



s1 = read_excel('123.xlsx','Товары')
s2 = get_data(s1)
s3 = analitica_price(s2)