import requests

from bs4 import BeautifulSoup as bs

import lxml

import json
day = 8

while day<=13:
    URL = f'https://kaktus.media/?lable=8&date=2026-06-{day}&order=time'

    responce = requests.get(URL)
    html= responce.content
    soup = bs(html,'lxml')

    news = soup.find_all('div',class_="Tag--article")

    data=[]
    for new in news:
        time = new.find('div', class_="ArticleItem--time").text.strip()
        img = new.find('img',class_='ArticleItem--image-img').get('src')
        title = new.find('a',class_= 'ArticleItem--name').text.strip()
        link = new.find('a',class_= 'ArticleItem--name').get('href').strip()
        # print(time,img,title,link)
        data.append({'title':title,'time':time,'img':img,'link':link})
    news = []
    print('Парсится страница:',day)
    for new in data:
        print(f'Парсится нововсть: {new['title']}')
        link = new['link']
        responce = requests.get(link)
        html = responce.content
        soup = bs(html,'lxml')
        list_info = soup.find('div',class_='BbCode').find_all('p')
        str_info = ''
        for p in list_info:
            str_info +=' ' + p.text
        prosmotr = soup.find('div',class_='Article--views')
        prosmotr1 = ''
        for p in prosmotr:
            prosmotr1 += 'Количество просмотров: '+p.text
        news.append({'title':new['title'],time:new['time'], 'img':new['img'],'info':str_info,'prosmotr':prosmotr1})
        

    with open('news.json','w',encoding='utf-8') as f:
        json.dump(news,f,ensure_ascii=False,indent=4)
    day +=1