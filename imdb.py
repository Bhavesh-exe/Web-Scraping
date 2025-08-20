import requests
from jedi.api import file_name
from lxml import html
from requests import Response
import requests
import pandas as pd
import os
file_name='imdb.csv'

def make_csv(data):
    df = pd.DataFrame([data])
    if os.path.exists(file_name):
        df.to_csv(file_name, index=False,mode='a',header=False)
    else:
        df.to_csv(file_name, index=False,mode='a',header=True)


headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'accept-language': 'en-US,en;q=0.5',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Brave";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'sec-gpc': '1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36'
}

response = requests.get('https://www.imdb.com/chart/top/', headers=headers)
content = html.fromstring(response.content)

try:
    url=content.xpath('//div[@class="ipc-title ipc-title--base ipc-title--title ipc-title--title--reduced ipc-title-link-no-icon ipc-title--on-textPrimary sc-d145e74b-2 kJNxDo cli-title with-margin"]/a/@href')
except:
    url=''

for url in url:
    import requests

    p_url='https://www.imdb.com'+url
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.5',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://www.imdb.com/chart/top/',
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

    params = {
        'ref_': 'chttp_t_1',
    }

    p_response = requests.get(p_url , params=params, headers=headers)
    p_content = html.fromstring(p_response.content)

    try:
        movie_name=''.join(p_content.xpath('//span[@class="hero__primary-text"]/text()'))
    except:
        movie_name:''

    try:
        year=''.join(p_content.xpath('//div[@class="sc-f9ad6c98-0 bqDcCk"]//li[1]/a/text()'))
    except:
        year=''

    try:
        rating=''.join(p_content.xpath('//span[@class="sc-d541859f-1 imUuxf"]//text()'))
    except:
        rating=''

    try:
        age_restriction=''.join(p_content.xpath('//div[@class="sc-f9ad6c98-0 bqDcCk"]//li[2]/a/text()'))
    except:
        age_restriction=''

    try:
        runtime=''.join(p_content.xpath('//div[@class="sc-f9ad6c98-0 bqDcCk"]//li[3]/text()'))
    except:
        runtime=''

    try:
        description=''.join(p_content.xpath('//section[@class="sc-f9ad6c98-4 fKmBsj"]/p//text()'))
    except:
        description=''

    data={
        'url':url,
        'movie_name': movie_name,
        'year': year,
        'rating': rating,
        'age_restriction': age_restriction,
        'runtime': runtime,
        'description': description,
        }
    make_csv(data)
