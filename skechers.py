from jedi.api import file_name
from lxml import html
from requests import Response
import requests
import pandas as pd
import os
file_name='skechers.csv'

def make_csv(data):
    df = pd.DataFrame([data])
    if os.path.exists(file_name):
        df.to_csv(file_name, index=False,mode='a',header=False)
    else:
        df.to_csv(file_name, index=False,mode='a',header=True)

page = 1
while True:
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.5',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://www.skechers.in/women/featured/new-arrivals?start=0',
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
        # 'cookie': 'sid=sclKYTg3Lovg3oUH82DNTcVxAVENsqviqq4; dwanonymous_994727fff0a64d37e3fbc8ef34b995e1=abQWM7WdRI680Uz6jZ8aP3WkG7; __cq_dnt=1; dw_dnt=1; dwsid=nu1ctcBfUhY07QEcplViD-pVF4X12td_fp3zPvR66Uc0D5rcJyLQ9R34DZ12iTxmbn9UVaoiELI-E5qMgjAIGA==; _px_f394gi7Fvmc43dfg_user_id=NGUwYzJiNDAtNTczYy0xMWYwLTgwYmItOWY1YmZlOTE2NTYw; KP_UIDz-ssn=0Nhr8EN2g7RT3wSXLxSIFdfaOG6D4KFIOMpt716QIWDkOmLOyTetnKLlCLS7DPrNp1HgwoOXigx9lGDuqQzHCeqyhpd0EEQywL0zlCG95eRlXQdG9tNr0bxoRV3uMGhLQxR3I1d9kJ6LKoiWNtfkFf1d22DogtWrwaRohIVO2wIE; KP_UIDz=0Nhr8EN2g7RT3wSXLxSIFdfaOG6D4KFIOMpt716QIWDkOmLOyTetnKLlCLS7DPrNp1HgwoOXigx9lGDuqQzHCeqyhpd0EEQywL0zlCG95eRlXQdG9tNr0bxoRV3uMGhLQxR3I1d9kJ6LKoiWNtfkFf1d22DogtWrwaRohIVO2wIE',
    }

    params = {
        'start': str(24* (page-1)),
        'sz': '24',
    }

    response = requests.get('https://www.skechers.in/women/featured/new-arrivals', params=params,  headers=headers)
    content = html.fromstring(response.content)

    try:
        p_url = content.xpath('//a[@class="link p-heading"]/@href')
    except:
        p_url = None

    if not p_url:
        break

    for url in p_url:
        n_url = url
        p_response = requests.get(n_url, headers=headers)
        p_content = html.fromstring(p_response.content)

        try:
            name=''.join(p_content.xpath('//div[@class="col"]//h2/text()'))
        except:
            name=None

        try:
            # price= ''.join(p_content.xpath('//span[@class="sales "]/span/text()'))
            price_raw = p_content.xpath('//span[@class="sales "]/span/text()')
            price_list = [p.strip() for p in price_raw if p.strip()]
            price = price_list[0] if price_list else None

        except:
            price=None

        data={
            'Name': name,
            'Price': price
        }
        make_csv(data)
        # print(price)
    page=+1
