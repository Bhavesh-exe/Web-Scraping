from jedi.api import file_name
from lxml import html
from requests import Response
import requests

page=1

while True:

    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.7',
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
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
        # 'cookie': '__Host-next-auth.csrf-token=cb258ff317499a2255b1199371cee0d85a0a8d5d1830fdd5cb77c4253e21669c%7Cb22777a339e37e7d3ffb2e819ae1be898a5ca5989d5889ab544b1cd3aebb9d69; __Secure-next-auth.callback-url=https%3A%2F%2Fgptstore.ai; cf_clearance=b.PqKfctkJHR4gRbyyXP.wRmhW.QzMuPmR6FArue0Eo-1751358842-1.2.1.1-qdShq8_FLjNCw9rnuY2tLT49Z3hiF.HOKNI9gYTuihsk1eNy11.diOstV4n.KdgXM1o_7G1w7jJq1Zzw9JkR1g0NZoOTj0vO3l935RVAvg1xJEf5KcQVZi0BSVJkLlrIahXh.uYb_4WSOU7SsdB4vq5G8o04qbS0FXcZOogpvM1iD24LZwYYllVdGgghuvvH5x_WC7xgJ92_xfR6WDk_n3G_M0XpShiGEiPF7n4VduCvlgVjuW3bpgAgpPrTT5zAW5lnYxpxY4TMsfc_xnDCZQkjtdfAKK1rYGqUz.LT7rUQVbbnUhGKqby4TQdcEWDW4jYmwSmK1Y7iB4oaSrj06.h66tc6zPcyvUNBQAZ_NqQ; ph_phc_NwPasoEFOb5YHKAdjamWq0K4d6sDqTq89tSVWovv4nN_posthog=%7B%22distinct_id%22%3A%220197c513-db7f-7d4a-bd17-fe8aef44f32c%22%2C%22%24sesid%22%3A%5B1751360008926%2C%220197c513-db82-7e68-a0b5-28cc94e05237%22%2C1751358102402%5D%7D',
    }

    params = {
        'page': f'{page}',
    }

    response = requests.get('https://gptstore.ai/gpts', params=params,  headers=headers)
    content = html.fromstring(response.content)

    try:
        url = content.xpath('//div[@class="flex w-full flex-col"]/a/@href')
    except:
        url=''

    if not url:
        break

    for url in url:
        import requests

        p_url='https://gptstore.ai'+url
        headers = {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
            'accept-language': 'en-US,en;q=0.7',
            'cache-control': 'max-age=0',
            'priority': 'u=0, i',
            'referer': 'https://gptstore.ai/gpts',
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
            # 'cookie': '__Host-next-auth.csrf-token=cb258ff317499a2255b1199371cee0d85a0a8d5d1830fdd5cb77c4253e21669c%7Cb22777a339e37e7d3ffb2e819ae1be898a5ca5989d5889ab544b1cd3aebb9d69; __Secure-next-auth.callback-url=https%3A%2F%2Fgptstore.ai; cf_clearance=b.PqKfctkJHR4gRbyyXP.wRmhW.QzMuPmR6FArue0Eo-1751358842-1.2.1.1-qdShq8_FLjNCw9rnuY2tLT49Z3hiF.HOKNI9gYTuihsk1eNy11.diOstV4n.KdgXM1o_7G1w7jJq1Zzw9JkR1g0NZoOTj0vO3l935RVAvg1xJEf5KcQVZi0BSVJkLlrIahXh.uYb_4WSOU7SsdB4vq5G8o04qbS0FXcZOogpvM1iD24LZwYYllVdGgghuvvH5x_WC7xgJ92_xfR6WDk_n3G_M0XpShiGEiPF7n4VduCvlgVjuW3bpgAgpPrTT5zAW5lnYxpxY4TMsfc_xnDCZQkjtdfAKK1rYGqUz.LT7rUQVbbnUhGKqby4TQdcEWDW4jYmwSmK1Y7iB4oaSrj06.h66tc6zPcyvUNBQAZ_NqQ; ph_phc_NwPasoEFOb5YHKAdjamWq0K4d6sDqTq89tSVWovv4nN_posthog=%7B%22distinct_id%22%3A%220197c513-db7f-7d4a-bd17-fe8aef44f32c%22%2C%22%24sesid%22%3A%5B1751359494041%2C%220197c513-db82-7e68-a0b5-28cc94e05237%22%2C1751358102402%5D%7D',
        }

        p_response = requests.get(p_url, headers=headers)
        p_content = html.fromstring(p_response.content)

        print(p_url)
    print(page)

    page+=1