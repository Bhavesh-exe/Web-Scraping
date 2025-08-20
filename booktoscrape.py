import requests
from jedi.api import file_name
from lxml import html
from requests import Response
import pandas as pd
import os
file_name='book.csv'

def make_csv(data):
    df = pd.DataFrame([data])
    if os.path.exists(file_name):
        df.to_csv(file_name, index=False,mode='a',header=False)
    else:
        df.to_csv(file_name, index=False,mode='a',header=True)

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'accept-language': 'en-US,en;q=0.6',
    'cache-control': 'max-age=0',
    'if-modified-since': 'Wed, 08 Feb 2023 21:02:32 GMT',
    'if-none-match': 'W/"63e40de8-c525"',
    'priority': 'u=0, i',
    'referer': 'https://books.toscrape.com/catalogue/page-2.html',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Brave";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'sec-gpc': '1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
}

response: Response = requests.get('https://books.toscrape.com/catalogue/page-1.html')
content=html.fromstring(response.text)

try:
    url=content.xpath('//div[@class="image_container"]//a/@href')
except:
    url=''

for url in url:
    import requests

    p_url='https://books.toscrape.com/catalogue/'+url

    p_response = requests.get(p_url,
        headers=headers,
    )
    p_content=html.fromstring(p_response.text)


    try:
        name=''.join(p_content.xpath('//div[@class="col-sm-6 product_main"]/h1/text()'))
    except:
        name=''

    try:
        price=''.join(p_content.xpath('//div[@class="col-sm-6 product_main"]/p[1]/text()'))
    except:
        price=''

    try:
        product_description=''.join(p_content.xpath('//article[@class="product_page"]/p/text()'))
    except:
        product_description=''

    try:
        image=''.join(p_content.xpath('//div[@class="item active"]/img/@src'))
    except:
        image=''

    data={
        'url': p_url,
        'name': name,
        'price': price,
        'product_description': product_description,
    }
    make_csv(data)
