from jedi.api import file_name
from lxml import html
from requests import Response
import requests
page=1
while True:
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.9',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://www.moleskine.com/shop/',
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
        # 'cookie': 'cquid=||; dwanonymous_e5dd1ba834d22e7f7d65332a4b1fd7e9=cd5HanznI6KxYrtXBJjbSUJI3i; __cq_dnt=0; dw_dnt=0; dwac_031d953feb4ae566dfbf90938c=TOQzxObfIn2vwz1bGwlwp361MISXvgZ2e2E%3D|dw-only|||EUR|false|Etc%2FUTC|true; sid=TOQzxObfIn2vwz1bGwlwp361MISXvgZ2e2E; dwsid=11oNpMVOpbZcK9HOWE2K4-ULDuS0L4G9iImy5s50v1C8vUY36a-wWToSzDozWYbrFMwwYY1iU9vLw-pKjW_RjA==; AKA_A2=A; forterToken=d8801072cba14376be3d71826be01e79_1751441257076_92_UAS9b_15ck; dwac_10e76b50b2189fd2b0a7ed1e4f=TOQzxObfIn2vwz1bGwlwp361MISXvgZ2e2E%3D|dw-only|||EUR|false|Etc%2FUTC|true; cqcid=aeNyA9xcS9MvTjIEq7FdeWbaRi; dwanonymous_7ad186a87c92467d3c0495460d6555fc=aeNyA9xcS9MvTjIEq7FdeWbaRi',
    }

    params = {
        'start': str(48 * (page - 1)) ,
        'sz': '48',
        'page': f'{page}',
    }

    response = requests.get('https://www.moleskine.com/shop/', params=params, headers=headers)
    content = html.fromstring(response.content)

    try:
        p_url=content.xpath('//a[@class="d-inline-block h-100"]/@href')
    except:
        p_url=None

    if not p_url:
        break

    for url in p_url:
        n_url=url
        p_response=requests.get(n_url, headers=headers)
        p_content = html.fromstring(p_response.content)

        try:
            name=''.join(p_content.xpath('//div[@class="d-flex align-items-center"]//h1//text()[1]'))
        except:
            name=''

        dict_name={
            'url':n_url,
            'name':name
            }
        print(dict_name)

    print(page)
    page+=1