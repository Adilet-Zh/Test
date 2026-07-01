import requests

from bs4 import BeautifulSoup as bs

import lxml

import json

# URL = 'https://enter.kg/computers/noutbuki_bishkek'
# response = requests.get(URL)
# html = response.content
# soup = bs(html,'lxml')
# noutbuki = soup.find_all('div', class_='row')
# data = []
# for noutbok in noutbuki:
#     title = noutbok.find('span', class_='prouct_name').text
#     price = noutbok.find('span',class_='price').text
#     img = 'https://enter.kg/' + noutbok.find('img').get('src')
#     data.append({"Название":title,"Прайс":price,"Картинка":img})

# with open('noutbooki.json','w',encoding='utf-8' ) as f:
#     json.dump(data,f,ensure_ascii=False, indent=4)


# URL = 'https://enter.kg/?productsublayout=0'
# response = requests.get(URL)
# html = response.content
# soup = bs(html,'lxml')
# data = []
# qr = soup.find('div',class_='custom')
# qr1 = 'https://enter.kg/'+qr.find('img').get('src')
# str1 = soup.find('div',class_='customtopinfo')
# str2 = str1.find('span',style='color: #ff0000; text-decoration: underline;').text
# kurs = soup.find('div',id='mod_currency').text

# data.append({'QR':qr1,'Внимание':str2,'Курс':kurs})


# with open('kartinki.json','w', encoding='utf-8') as f:
#     json.dump(data,f,ensure_ascii=False,indent=4)

# response = requests.get('https://enter.kg')
# html = response.content
# soup = bs(html,'lxml')
# print(soup.find('div', id = 'mod_currency').text)
# print('https://enter.kg/'+soup.find('div', class_='custom').find('img').get('src'))
# print(soup.find('div', class_='customtopinfo').find_all('div')[2].text)