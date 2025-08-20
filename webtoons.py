import requests
from jedi.api import file_name
from lxml import html
from requests import Response

import requests

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'accept-language': 'en-US,en;q=0.9',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://www.webtoons.com/en/genres',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Brave";v="138"',
    'sec-ch-ua-full-version-list': '"Not)A;Brand";v="8.0.0.0", "Chromium";v="138.0.0.0", "Brave";v="138.0.0.0"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"',
    'sec-ch-ua-platform-version': '"19.0.0"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'sec-gpc': '1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    # 'cookie': 'locale=en; countryCode=IN; needGDPR=false; needCOPPA=false; needCCPA=false; newlyAddedAndInitialized=nv; timezoneOffset=+5.5; ctZoneId=Asia/Calcutta',
}

params = {
    'sortOrder': 'MANA',
}

response = requests.get('https://www.webtoons.com/en/genres/fantasy', params=params, headers=headers)

content = html.fromstring(response.content)

try:
    url = content.xpath('//ul[@class="webtoon_list"]/li/a/@href')
except:
    url = ''

for url in url:
    import requests

    params = {
        'title_no': '6202',
    }

    p_response = requests.get(url, params=params,
                              headers=headers)
    p_content = html.fromstring(p_response.content)

    print(url)

