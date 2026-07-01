import requests

from bs4 import BeautifulSoup as bs

import lxml

import json

parsing = 1

while parsing<=50:
    URL = 'https://books.toscrape.com/catalogue/category/books/horror_31/'

    response = requests.get(URL)
    html = response.content
    soup = bs(html,'lxml')

    books = soup.find_all('li',class_='col-xs-6 col-sm-4 col-md-3 col-lg-3')

    horror_books = []

    for book in books:
        title = book.find('article', class_='product_pod').find('h3').find('a').text
        price = book.find('div',class_='product_price').find('p').text
        img ="https://books.toscrape.com/" + book.find('div',class_= 'image_container').find('img').get('src')
        horror_books.append({'title':title,'price':price,'img':img})
    print(horror_books)

    with open('books.json','w',encoding='utf-8') as f:
        json.dump(horror_books,f,ensure_ascii=False,indent=4)
    

# URL = 'https://books.toscrape.com/catalogue/category/books_1'

# response = requests.get(URL)
# html = response.content
# soup = bs(html,'lxml')

# category = soup.find_all('ul', class_='nav nav-list')

# categor = []
# for c in category:
#     name = c.find('li').find('a').get('href').replace("split('/')[2].split('_')[0]", '')
    

# with open('category.json','w',encoding='utf-8') as f:
#     json.dump(categor,f,ensure_ascii=False,indent=4)

# parsing = 1

# while parsing<=50:
#     URL = 'https://books.toscrape.com/index.html'

#     response = requests.get(URL)
#     html = response.content
#     soup = bs(html,'lxml')

#     categoryes = soup.find_all('ul',class_='nav nav-list')
    