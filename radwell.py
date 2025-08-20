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
        'referer': 'https://www.radwell.eu/uk/automation-and-control-systems/specialized-control-systems/current-limiters.html',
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
        # 'cookie': 'form_key=dzvjwrfAneXobJfk; last_visited_store=uk; PHPSESSID=4eaced87e318c284d240acbeeba16ab6; mage-cache-sessid=true; section_data_ids=%7B%22messages%22%3A1751436406%2C%22customer%22%3A1751436406%2C%22compare-products%22%3A1751436406%2C%22last-ordered-items%22%3A1751436406%2C%22requisition%22%3A1751436406%2C%22cart%22%3A1751436406%2C%22directory-data%22%3A1751436406%2C%22captcha%22%3A1751436406%2C%22wishlist%22%3A1751436406%2C%22company%22%3A1751436406%2C%22company_authorization%22%3A1751436406%2C%22customer-companies%22%3A1751436406%2C%22negotiable_quote%22%3A1751436406%2C%22instant-purchase%22%3A1751436406%2C%22loggedAsCustomer%22%3A1751436406%2C%22multiplewishlist%22%3A1751436406%2C%22purchase_order%22%3A1751436406%2C%22persistent%22%3A1751436406%2C%22review%22%3A1751436406%2C%22payments%22%3A1751436406%2C%22hyva_enterprise%22%3A1751436406%2C%22recently_viewed_product%22%3A1751436406%2C%22recently_compared_product%22%3A1751436406%2C%22product_data_storage%22%3A1751436406%2C%22paypal-billing-agreement%22%3A1751436406%7D; private_content_version=c8c9ce9b4d8f9d263dc2cd34a1f1e54b; datadome=FdLBmB3X_HQ3O4_WJu__~neBF1_d3mKZ2U_dmtF0S5XQWtHJ~rMOAtpXMoEEa0ne9kHF8CMyJKwWH5aTCBEWPSVLNXg1t8HE306YGdVNIqyofJf6dY_JVnUmeo3PZDgN',
    }

    params = {
        'p': f'{page}',
    }

    response = requests.get(
        'https://www.radwell.eu/uk/automation-and-control-systems/specialized-control-systems/current-limiters.html',
        params=params,
    )

    content = html.fromstring(response.content)

    try:
        p_url = content.xpath('//a[@class="item product product-item  md:pb-5 w-full relative flex flex-col h-full"]/@href')
    except:
        p_url = None

    print(p_url)
    for url in p_url:
        n_url= url
        p_response = requests.get(n_url, headers=headers,)
        p_content = html.fromstring(p_response.content)

        try:
            price = p_content.xpath('//span[@class="text-body-5 font-light text-primary-lighter flex justify-end"]//span[@class="font-bold"]/text()')
        except:
            price= ''

        name_dict={
            'Price':price
        }
        print(name_dict)

    page+=1