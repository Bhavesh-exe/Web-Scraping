from jedi.api import file_name
from lxml import html
from requests import Response
import requests

page= 1
while True:

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.6',
        'cache-control': 'max-age=0',
        'if-none-match': '"2f2eed57d3e27edeba12a687dd9bf8f4"',
        'priority': 'u=0, i',
        'referer': 'https://harcourts.net/nz/listings',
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
        # 'cookie': 'AMCVS_09751DD56138B1150A495C09%40AdobeOrg=1; XSRF-TOKEN=eyJpdiI6ImpjMlBPYTJwdi9Qd2xWWlVBVEZrc0E9PSIsInZhbHVlIjoiOFRmaFQya2o0L1Juc3cxcHZYMy95R29Lai9CMlY0SllpaFNmOGFKMWUySjlrLyt0YlMraG53WEpCa1phMUdOakZvb2dEeDZOdm1oakVhSllYd2ZDQVBjVFdlNDdzeFpMTko4eVVSakZMbjdFNXB6S2U0WWc2NjFUdHZhMDJCUEoiLCJtYWMiOiI2YzU3MTVlZmM0NzUyODZmZDA2NWQ3YjlmNWY3MDJjMTMzMmYzMWRiYWU2OGU1ZTNmYjdlMGQ4MDI0ODYwNmNjIiwidGFnIjoiIn0%3D; tokyo_session=eyJpdiI6ImM1QmhtazJRUzU4TFpOL3ZoR2sxR1E9PSIsInZhbHVlIjoiT1k4UTQyRTg1bFJjWHBVNzVGY2pETC9xeVU3bXFyakJ5UEgxek0wbkZ3ckFzMXlQLzI5K1p5OVFMVThJOTRzZFZ6Z1VZYThXeEdMS0NyQ1BYQWNsRXBiVEhza3N3RGVma2JSQml6ZEkxcGpGYnZLaDRpaWM0T2Q3em1LWjN6VUEiLCJtYWMiOiJlNmIzYmY3YjRjMGYzOTNhMjcwMzJhYjVkMzk1ZTFiZjM1MTBhNmVlZDA5YWI5YzYyMDVhNWFhNzc5ODgxZTA3IiwidGFnIjoiIn0%3D; AMCV_09751DD56138B1150A495C09%40AdobeOrg=-1124106680%7CMCIDTS%7C20271%7CMCMID%7C42808822361807902702573508657970896343%7CMCOPTOUT-1751376786s%7CNONE%7CvVersion%7C5.2.0',
    }

    params = {
        'include-suburb': '1',
        'showSurroundMsg': '1',
        'page': f'{page}',
    }

    response = requests.get('https://harcourts.net/nz/listings', params=params, headers=headers)
    content = html.fromstring(response.content)

    try:
        product_urls=content.xpath('//div[@class="property-image"]//a/@href')
    except:
        product_urls=''

    if not product_urls:
        break

    for url in product_urls:
        n_url='https://harcourts.net'+url

        p_response = requests.get(n_url, headers=headers,)
        p_content = html.fromstring(p_response.content)

        try:
            location=''.join(p_content.xpath('//div[@class="col-12"]/h1/text()'))
        except:
            location=''

        try:
            price=''.join(p_content.xpath('//div[@class="col-12"]/h3/text()'))
        except:
            price=''

        data={
            'location': location,
            'price': price,
            'url': n_url
        }
        print(data)
    print(page)
    page+=1