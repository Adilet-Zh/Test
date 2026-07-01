from collections import Counter
from openpyxl import load_workbook, Workbook


def read_excel(file_name, sheet_name):
    wb = load_workbook(file_name)
    return wb[sheet_name]


def get_data(sheet):
    rows = sheet.iter_rows(values_only=True)
    columns_name = next(rows)
    data = []

    for row in rows:
        item = {}
        for index, column_name in enumerate(columns_name):
            item[column_name] = row[index]
        data.append(item)

    return data


def full_name(employee):
    return f"{employee['Имя']} {employee['Фамилия']}"


def analitika_products(data):
    max_price_product = max(data, key=lambda product: product["Цена"])
    min_price_product = min(data, key=lambda product: product["Цена"])
    max_quantity_product = max(data, key=lambda product: product["Сколько на складе"])
    min_quantity_product = min(data, key=lambda product: product["Сколько на складе"])

    categories_count = Counter(product["Категория товаров"] for product in data)

    return {
        "MinPrice": min_price_product['Цена'],
        "MaxPrice": max_price_product['Цена'],
        "MinCategory": categories_count.most_common()[-1][0],
        "MaxCategory": categories_count.most_common(1)[0][0],
        "MaxProduct": max_quantity_product['Сколько на складе'],
        "MinProduct": min_quantity_product['Сколько на складе'],
    }


def analitika_staff(data):
    oldest_employee = max(data, key=lambda employee: employee["Возраст"])
    youngest_employee = min(data, key=lambda employee: employee["Возраст"])

    age_count = Counter(employee["Возраст"] for employee in data)
    department_count = Counter(employee["Отдел"] for employee in data)

    min_salary_employee = min(data, key=lambda employee: employee["Зарплата"])
    max_salary_employee = max(data, key=lambda employee: employee["Зарплата"])
    average_salary = sum(employee["Зарплата"] for employee in data) / len(data)

    return {
        "Самый старший сотрудник": full_name(oldest_employee),
        "Самый младший сотрудник": full_name(youngest_employee),
        "Самый частый возраст": age_count.most_common(1)[0][0],
        "Отдел с максимумом сотрудников": department_count.most_common(1)[0][0],
        "Минимальная зарплата": min_salary_employee['Зарплата'],
        "Максимальная зарплата": max_salary_employee["Зарплата"],
        "Средняя зарплата": round(average_salary, 2),
    }


ws1 = read_excel("products.xlsx", "Товары")
ws2 = read_excel("products.xlsx", "Сотрудники")

products = get_data(ws1)
staff = get_data(ws2)

products_result = analitika_products(products)
staff_result = analitika_staff(staff)

# {"MinPrice":123, "MaxPrice":202323, "Avg":189922}
wb = Workbook() # создаем новую книжку
ws = wb.active # выбираем активный лист 
ws.title = 'Аналитика по товарам' # задаем название для нашего листа
columns = list(products_result.keys()) # из словаря с аналитикой достаем ключи 
ws.append(columns) # эти ключи добавляем в наш лист, они там станут названиями сталбцов
row = list(products_result.values()) # из словаря с аналитокой достал значения
ws.append(row) # эти значения записал в наш лист
wb.save('Analitika.xlsx') # сохранил книжку с листом как файл Analitiks.xlsx

wb = Workbook()
ws = wb.active
ws.title = 'Аналитика по сотрудникам'
columns = list(staff_result.keys())
ws.append(columns)
row = list(staff_result.values())
ws.append(row)
wb.save('Аналитика_сотр.xlsx')



# wb = Workbook()
# ws = wb.active
# ws.title = 'Пример'
# a = [12,12,342,3]
# b = [34,12,4,1,12]
# ws.append(a)
# ws.append(b)
# wb.save('Primer.xlsx')



# wb = Workbook()
# ws = wb.active
# ws.title = 'Гости'
# list1 = [
#     {'name':'Sultan', 'age':30},
#     {'name':'Tima', 'age':40},
#     {'name':'Saule', 'age':20},
#     {'name':'Aiperi', 'age':26}
# ]

# columns = ['name', 'age']
# ws.append(columns)

# for user in list1:
#     row = list(user.values()) 
#     ws.append(row)

# wb.save('Users.xlsx')


