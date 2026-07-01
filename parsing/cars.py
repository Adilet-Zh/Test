import requests

from bs4 import BeautifulSoup as bs

import lxml

import json

URL = 'https://turbo.kg/'
response = requests.get(URL)
html = response.content
soup = bs(html,'lxml')
cars = soup.find_all('div', class_='media-item card')
data = []
for car in cars:
    html_with_year_price = car.find('p', class_='mb-1').find_all('b')
    if len(html_with_year_price)==1:
        year = None
        price = html_with_year_price[0].text
    else:
        year = html_with_year_price[0].text
        price = html_with_year_price[1].text
    price = car.find('b', class_='float-right').text
    img = 'https://turbo.kg/' +car.find('a',class_='d-block').find('img').get('src')
    data.append({'year':year,'price':price,'img':img})

with open('cars.json','w',encoding='utf-8') as f:
    json.dump(data,f,ensure_ascii=False, indent=4)
