from jedi.api import file_name
from lxml import html
from requests import Response
import requests
import pandas as pd
import os
file_name='wolf_automation.csv'

def make_csv(data):
    df = pd.DataFrame([data])
    if os.path.exists(file_name):
        df.to_csv(file_name, index=False,mode='a',header=False)
    else:
        df.to_csv(file_name, index=False,mode='a',header=True)

page=1
while True:

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.5',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://www.wolfautomation.com/brands',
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
        # 'cookie': 'SF-CSRF-TOKEN=96612158-b9bf-401a-ab3d-bc1697ec85b1; fornax_anonymousId=4ff8b77e-bb40-4143-a535-d6e3963e0615; XSRF-TOKEN=89a24d245d4042cf3495854b3d1efd7217008d5df385ea9530a8788495c6023f; SHOP_SESSION_TOKEN=b770605e-93fa-4217-b1a0-11aaf156b45d; messagesUtk=b8b74d1fdd6b4969860fc18488fc732c; athena_short_visit_id=382a34fb-924e-4530-be5f-31bc2e16bed6:1751445820; __cf_bm=dnbCDh1O7MY43TjCEEgaBNhLC7Y9ND4KDg_FHGp0g3E-1751445821-1.0.1.1-4aDLbNHqf6J0Kvz_3GuAckGK6mVExdzs6WCOwiO2BVnojFTj3t1vlGlTHJuH6ZFROYMROT2RSO7_zYrfpU4UxoTT8KpkxbBEYhv8WnJY8kQ; cf_clearance=kjLEez2vSU9D9lg.sXW4wtgcJ8Ub6aVeGOn6n0XnC.E-1751445823-1.2.1.1-dpekbV1B_G6eID2Cqd2t.Bfi5ea6j8Ob_gBbUBt1sItugdetc.eFeRjUEY29tfY2xIsDgmAiMMoj5CyqRVc8ZxKDk4rKPa8PbHu45pxsEBy7sCDBQoLdu9PUWxo73b1m4IHk_IAiG5vAARDP7sAMCrgH4kWmfJ90I6JsJ0sdHLupX6BHyhgsI_fUF2drv3Zo_xKYpo67FogzC3fZuL75SPc7WiQfNQGCou5raCqG3roGCKdPxZp4Ggf99YnncF4ZikM4HCV9_IsziCagCRcEUccEyFmUWUUYkUFchaq5rMDqTdqKrT2m2URf7gP3vqG_8Trvwn8QIBWskyNi1BwJfx3N7ik1ebNMvJCbjTZ3rHY; Shopper-Pref=DDF93300B823F29CBBB90A97CE48561388BEF3D8-1752050741974-x%7B%22cur%22%3A%22USD%22%2C%22funcConsent%22%3Atrue%7D',
    }

    params = {
        '_bc_fsnf[0]': '1',
        '_bc_fsnf[1]': '1',
        'category[0]': '42',
        'category[1]': '42',
        'page': f'{page}',
    }

    response = requests.get('https://www.wolfautomation.com/brands/ac-tech/', params=params, headers=headers)
    content = html.fromstring(response.content)

    try:
        p_url = content.xpath('//figure[@class="card-figure"]//a/@href')
    except:
        p_url = ''

    if not p_url:
        break

    for url in p_url:
        n_url = url
        n_response = requests.get(n_url, headers=headers)
        n_content = html.fromstring(n_response.content)

        try:
            serial_no = ''.join(n_content.xpath('//div[@class="ob-title-wrap"]//h1/text()'))
        except:
            serial_no = ''

        try:
            price=''.join(n_content.xpath('//div[@class="productView-price"]//span[@class="price price--withoutTax"]/text()'))
        except:
            price = ''

        data = {
            'url': n_url,
            'serial_no': serial_no,
            'price': price,
        }
        # make_csv(data)
        print(n_url)

    print(page)
    page += 1