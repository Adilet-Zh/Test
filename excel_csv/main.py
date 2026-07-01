# from openpyxl import load_workbook

# wb = load_workbook('products.xlsx')
# ws = wb.active
# products = []
# for row in ws.iter_rows(values_only=True):
#     products.append({'title':row[0],'price':row[1],'description':row[2],'quantity':row[3],'category':row[4]})

# for product in products:
#     print(product,'\n')


# from openpyxl import load_workbook, Workbook


# def read_excel(file_name, sheet_name):
#     wb = load_workbook(file_name)
#     return wb[sheet_name]


# def get_data(sheet):
#     rows = sheet.iter_rows(values_only=True)
#     columns_name = next(rows)
#     data = []
#     dict_ = {}
#     for j in range(len(columns_name)):
#         dict_[columns_name[j]] = j


#     for i in rows:
#         dict2 = {}
#         for k, v in dict_.items(): # 'Цена', 1
#             dict2[k] = i[v]
#         data.append(dict2)
#     return data


# ws1 = read_excel('products.xlsx', 'Товары')
# ws2 = read_excel('products.xlsx', 'Сотрудники')


# products = get_data(ws1)
# staff = get_data(ws2)


# # print(products)
# # print(staff)

# def analitica_producto(data):
#     categories = []
#     # price_1 = 0
#     for product in data:
#         categories.append(product['Категория товаров'])
#     #     if product['Цена']>price_1:
#     #         price_1 = product['Цена']
#     #         result = product

#     unique_categories = list(set(categories))
#     for unique_category in unique_categories:
#         count_category = 0
#         if categories.count(unique_category)>count_category:
#             count_category=categories.count(unique_category)
#             result = unique_category
#     print(result)
        
#     print(result)
    
#     for product in data:
#         if product['Цена']<price_1:
#             price_1 = product['Цена']
#             result = product
#     print(result)

# # analitica_producto(products)

# def analitica_staff(data):
#     age1 = 0
#     age2 = 0
#     ages = []
#     for person in data:
#         ages.append(person['Возраст'])
#         if person['Возраст']>age1:
#             age1 = person['Возраст']
#     print(age1)

#     for person in data:
#         # print(person)
#         if person['Возраст']<age1:
#             age2 = person['Возраст']
#     print(age2)


#     unique_ages = list(set(ages))
#     count_age = 0
#     for unique_age in unique_ages:
#         if ages.count(unique_age)>count_age:
#             count_age = ages.count(unique_age)
#             result1 = unique_age
#     print(result1)

#     for unique_age in unique_ages:
#             if ages.count(unique_age)<count_age:
#                 count_age = ages.count(unique_age)
#                 result2 = unique_age
#     print(result2)

    



# analitica_staff(staff)


# wb = Workbook()
# ws = wb.active
# ws.title = 'Аналитика по товарам'

####
# wb = load_workbook('products.xlsx')
# ws = wb.active
# products = []
# for row in ws.iter_rows(values_only=True):
#     products.append({'title':row[0],'price':row[1],'description':row[2],'quantity':row[3],'category':row[4]})

# for product in products:
#     print(product,'\n')
####

from openpyxl import load_workbook, Workbook

def read_file(file_name,sheet_name):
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


def analitica_sales(data):
    sales = []
    profit = 0
    for i in data:
        quantity = i['Количество']
        price = i['Цена']
        if quantity is None or price is None:
            continue
        sales_amount = quantity*price
        sales.append({'Сумма продаж':sales_amount})


    return sales

def analitica_profit(data):
    sales = []
    profit = 0
    for i in data:
        quantity = i['Количество']
        price = i['Цена']
        if quantity is None or price is None:
            continue
        sales_amount = quantity*price
        sales.append({'Сумма продаж':sales_amount})
        profit +=sales_amount


    return profit

def max_quantity(data):
    max_quantity = 0
    for product in data:
        quantity = product['Количество']
        if quantity == None:
            continue
        if quantity>max_quantity:
            max_quantity = quantity
    return f'Самое большое кол-во продаж: {max_quantity}'





sales = read_file('sales.xlsx','Sales')
sales1 = get_data(sales)
sales2 = analitica_sales(sales1)
sales3 = max_quantity(sales1)
sales4 = analitica_profit(sales1)
# print(sales3)


wb = Workbook()
ws = wb.active
ws.title = 'Summer'
ws.append([sales3])
ws.append([sales4])
wb.save('Primer.xlsx')