import requests
from jedi.api import file_name
from lxml import html
from requests import Response
import requests
import pandas as pd
import os
file_name='denik_book.csv'

def make_csv(data):
    df = pd.DataFrame([data])
    if os.path.exists(file_name):
        df.to_csv(file_name, index=False,mode='a',header=False)
    else:
        df.to_csv(file_name, index=False,mode='a',header=True)

headers = {
    'Referer': 'https://denik.com/',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Brave";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}

response = requests.get('https://denik.com/collections/view-all', headers=headers)
content = html.fromstring(response.content)


try:
    url=content.xpath('//div[@class="product-grid-item__container"]/a/@href')

except:
    url=''

for url in url:
    import requests

    p_url='https://denik.com'+url

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.8',
        'cache-control': 'max-age=0',
        'if-none-match': '"cacheable:664ac1ffafc33bc1d5b5568caf138556"',
        'priority': 'u=0, i',
        'referer': 'https://denik.com/collections/view-all',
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
        # 'cookie': 'localization=US; cart_currency=USD; _shopify_y=9333b5f3-9994-49cb-b0c2-96e44220c6eb; _tracking_consent=3s.AMP_INGJ_f_f_Fm4CF3xQTsejU04XK3wGcA; _orig_referrer=; _landing_page=%2F; shopify_pay_redirect=pending; rmc_logged_in_at=null; _shopify_essential=:AZfAXn43AAEA5WEv_lWzxLogWIGTd8tWPbkPj0vhy7b---4SQNvrqRBwfPa8o8YQAwYGT7XiUPvmxsFQZqyYGQuq_Zw5femSeYl1JUdr_00cd-6N:; shopify_recently_viewed=lavender-notebook,super-tape; _shopify_s=a8ac552e-9238-45a7-8516-581a36646c11; keep_alive=eyJ2IjoyLCJ0cyI6MTc1MTI3OTk0MjA0NiwiZW52Ijp7IndkIjowLCJ1YSI6MSwiY3YiOjEsImJyIjoxfSwiYmh2Ijp7Im1hIjowLCJjYSI6MCwia2EiOjAsInNhIjowLCJ0YSI6MCwia2JhIjowLCJ0IjowLCJubSI6MCwibXMiOjAsIm1qIjowLCJtc3AiOjAsInZjIjowLCJjcCI6MCwicmMiOjAsImtqIjowLCJraSI6MCwic3MiOjAsInNqIjowLCJzc20iOjAsInNwIjowLCJ0cyI6MCwidGoiOjAsInRwIjowLCJ0c20iOjB9LCJzZXMiOnsicCI6NywicyI6MTc1MTI3OTA4MTkyNSwiZCI6ODE1fX0%3D',
    }

    p_response = requests.get(p_url, headers=headers)
    p_content = html.fromstring(p_response.text)


    try:
        name=''.join(p_content.xpath('//div[@class="product__title__wrapper"]/h1/text()'))
    except:
        name=''

    try:
        price=''.join(p_content.xpath('//span[@class="product__price accent-size-5"]/span/text()'))
    except:
        price=''

    try:
        artist=''.join(p_content.xpath('//div[@class="product-description__inner"]//p[1]//a[1]'))
    except:
        artist=''

    try:
        description=''.join(p_content.xpath('//div[@class="product-description__content product-description__content--truncate"]/p[2]/text()'))
    except:
        description=''

    data = {
        'name':name,
        'price':price,
        'artist':artist,
        'description':description,
        'url':url
    }
    make_csv(data)