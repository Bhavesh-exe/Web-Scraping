from jedi.api import file_name
from lxml import html
from requests import Response
import requests
page = 1
# while True:
    # headers = {
    #     'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    #     'accept-language': 'en-US,en;q=0.6',
    #     'cache-control': 'max-age=0',
    #     'priority': 'u=0, i',
    #     'referer': 'https://www.eccololtd.com/',
    #     'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Brave";v="138"',
    #     'sec-ch-ua-mobile': '?0',
    #     'sec-ch-ua-platform': '"Windows"',
    #     'sec-fetch-dest': 'document',
    #     'sec-fetch-mode': 'navigate',
    #     'sec-fetch-site': 'same-origin',
    #     'sec-fetch-user': '?1',
    #     'sec-gpc': '1',
    #     'upgrade-insecure-requests': '1',
    #     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    #     # 'cookie': 'localization=US; cart_currency=USD; _shopify_y=1fa315a5-6c52-454c-a9f8-d2aa1ef6f7ba; _tracking_consent=3s.AMP_INGJ_f_f_qrhutx7nT32Bmt94p5-P1w; _orig_referrer=https%3A%2F%2Fdocs.google.com%2F; _landing_page=%2F; klip-session_uid=Zki5WlFv4ANHZKHmYP5lsAfxl; shopify_pay_redirect=pending; _shopify_essential=%3AAZfKgec0AAEAsNfWiO9ikv1c6ludAx7CUQ4ekTXO8FfC5oa445PB_s8iiPULx-dELzNXqbTgd0j8AxG3nUaWPVcKT4CYRVs7EiAqoLTZ-aQgiCwn%3A; cart=Z2NwLWFzaWEtc291dGhlYXN0MTowMUpaNTgzU0s0R1AyNjlLSzBDQ1BISzg3Sw%3Fkey%3Df29189ba483dcc2037daad5c6c79a611; cart_sig=3f5f2b2f5d1057dca1ae56446bd2eb64; _shopify_s=a44a9c90-fef9-4504-a33f-8ad584afdf85; keep_alive=eyJ2IjoyLCJ0cyI6MTc1MTQ0OTM2MzU0MCwiZW52Ijp7IndkIjowLCJ1YSI6MSwiY3YiOjEsImJyIjoxfSwiYmh2Ijp7Im1hIjo4NSwiY2EiOjQsImthIjoyNSwic2EiOjU3LCJ0YSI6MCwia2JhIjowLCJ0Ijo3NSwibm0iOjEsIm1zIjowLjUsIm1qIjowLjQyLCJtc3AiOjAuMjYsInZjIjoxLCJjcCI6MC4yOCwicmMiOjAuMjYsImtqIjowLjc0LCJraSI6NzQ1OC4zNSwic3MiOjEuMzYsInNqIjoxLjM0LCJzc20iOjAuOTQsInNwIjoyLCJ0cyI6MCwidGoiOjAsInRwIjowLCJ0c20iOjB9LCJzZXMiOnsicCI6NywicyI6MTc1MTQ0OTE5ODc3MCwiZCI6MTU4fX0%3D',
    # }

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'accept-language': 'en-US,en;q=0.6',
    'cache-control': 'max-age=0',
    'if-none-match': '"cacheable:369e506bce670b913403fdbed1ba7245"',
    'priority': 'u=0, i',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Brave";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'none',
    'sec-fetch-user': '?1',
    'sec-gpc': '1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    # 'cookie': 'localization=US; cart_currency=USD; _shopify_y=1fa315a5-6c52-454c-a9f8-d2aa1ef6f7ba; _tracking_consent=3s.AMP_INGJ_f_f_qrhutx7nT32Bmt94p5-P1w; _orig_referrer=https%3A%2F%2Fdocs.google.com%2F; _landing_page=%2F; klip-session_uid=Zki5WlFv4ANHZKHmYP5lsAfxl; _shopify_essential=%3AAZfKgec0AAEAsNfWiO9ikv1c6ludAx7CUQ4ekTXO8FfC5oa445PB_s8iiPULx-dELzNXqbTgd0j8AxG3nUaWPVcKT4CYRVs7EiAqoLTZ-aQgiCwn%3A; cart=Z2NwLWFzaWEtc291dGhlYXN0MTowMUpaNTgzU0s0R1AyNjlLSzBDQ1BISzg3Sw%3Fkey%3Df29189ba483dcc2037daad5c6c79a611; cart_sig=3f5f2b2f5d1057dca1ae56446bd2eb64; shopify_pay_redirect=pending; _shopify_s=a44a9c90-fef9-4504-a33f-8ad584afdf85; keep_alive=eyJ2IjoyLCJ0cyI6MTc1MTQ1NDEyNzQ1NCwiZW52Ijp7IndkIjowLCJ1YSI6MSwiY3YiOjEsImJyIjoxfSwiYmh2Ijp7Im1hIjo1NCwiY2EiOjAsImthIjoxLCJzYSI6MTEsInRhIjowLCJrYmEiOjAsInQiOjQ2OCwibm0iOjEsIm1zIjowLjI1LCJtaiI6MC4zNywibXNwIjowLjM3LCJ2YyI6MCwiY3AiOjAsInJjIjowLCJraiI6MCwia2kiOjAsInNzIjowLjIyLCJzaiI6MC4yNSwic3NtIjowLjc1LCJzcCI6NiwidHMiOjAsInRqIjowLCJ0cCI6MCwidHNtIjowfSwic2VzIjp7InAiOjEyLCJzIjoxNzUxNDQ5MTk4NzcwLCJkIjo0ODAzfX0%3D',
}

params = {
    'page': f'{page}',
    'phcursor': 'eyJhbGciOiJIUzI1NiJ9.eyJzayI6InBvc2l0aW9uIiwic3YiOjQ5LCJkIjoiZiIsInVpZCI6MzgxODg3NjA3OTMzNzEsImwiOjQ4LCJvIjowLCJyIjoiQ0RQIiwidiI6MX0.rjWabm0eMIMJc65H2UVQMJnDOgwZ0CXoITeALfsnunc',
}


response = requests.get('https://www.eccololtd.com/collections/journals',  headers=headers)
content = html.fromstring(response.content)


try:
    p_url = content.xpath('//div[@class="product-card__figure"]//a/@href')
except:
    p_url = ''

# if not p_url:
    # break

for url in p_url:
    n_url = 'https://www.eccololtd.com'+ url
    n_response = requests.get(n_url, headers=headers)
    n_content = html.fromstring(n_response.content)

    try:
        name = ''.join(n_content.xpath('//div[@class="product-info__block-item"]//h1/text()'))
    except:
        name = ''

    try:
        price=''.join(n_content.xpath('//sale-price/text()'))
    except:
        price = ''

    data = {
        'url': n_url,
        'name': name,
        'price': price,
    }
    print(name)

print(page)
# page+=1