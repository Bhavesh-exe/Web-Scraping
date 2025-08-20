from jedi.api import file_name
from lxml import html
from requests import Response
import requests
import pandas as pd
import os
file_name='mattress.csv'

def make_csv(data):
    df = pd.DataFrame([data])
    if os.path.exists(file_name):
        df.to_csv(file_name, index=False,mode='a',header=False)
    else:
        df.to_csv(file_name, index=False,mode='a',header=True)


headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'accept-language': 'en-US,en;q=0.8',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://en.sleepcountry.ca/pillows/',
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
    # 'cookie': "SF-CSRF-TOKEN=0960127c-ec21-406b-97a8-1adc483ec633; fornax_anonymousId=ada12705-ffc3-495a-ba4e-781117226ecb; athena_short_visit_id=017b276d-5eb5-413f-9032-cee908e784c5:1751284482; XSRF-TOKEN=af9d94e6ec67fce7fe6e7d11ea8a0b62e76b484987eed61cb06fe8f632494925; SHOP_SESSION_TOKEN=34ce855c-9c83-48cc-8704-88ea95baa9b9; _dyjsession=g5vdirklttoj3eq5jfvdustksqut67pb; dy_fs_page=en.sleepcountry.ca; checkout_continuity_service=f9c2ce35-dc82-4c8e-872f-5b4ef9ff8b34; tracker_device=f9c2ce35-dc82-4c8e-872f-5b4ef9ff8b34; _dyid=1360087325440375558; _dy_geo=IN.AS.IN_GJ.IN_GJ_Ahmedabad; _dy_df_geo=India..Ahmedabad; __zlcmid=1SPnjEXcrAYbas4; lastVisitedCategory=326; _dy_toffset=0; __cf_bm=SUfqmaB6YjPGOoRt9w65MrItJuxEcNWzNqOr0cMNxR4-1751286839-1.0.1.1-1DSwKMDIwz.1jyJkA_iBAGS5dVRvQhYOajywQvpLDEf3A7IUMCjBxEKWorMvGmtHjMwjbwKOhpeNexIqI7LX32bYeOn_d933HdmeiuAMIBM; _dyid_server=1360087325440375558; _dy_soct=1751287020!2463870.0'2528150.0'2921347.-2532'2934550.-2522!; Shopper-Pref=A19D3F86E3672EC0F732656EC47DD30CCA73234C-1751891822744-x%7B%22cur%22%3A%22CAD%22%2C%22funcConsent%22%3Atrue%7D",
}

params = {
    'search_query_adv': 'mattresses',
}

response = requests.get('https://en.sleepcountry.ca/search.php', params=params,headers=headers)
content = html.fromstring(response.content)

try:
    all_url=content.xpath('//a[@class="card-figure__link"]/@href')
except:
    all_url=''

for url in all_url:
    import requests

    p_url= url
    headers = {
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
        'accept-language': 'en-US,en;q=0.8',
        'cache-control': 'max-age=0',
        'priority': 'u=0, i',
        'referer': 'https://en.sleepcountry.ca/search.php?search_query_adv=mattresses',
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
        # 'cookie': "_dyid_server=1360087325440375558; SF-CSRF-TOKEN=0960127c-ec21-406b-97a8-1adc483ec633; fornax_anonymousId=ada12705-ffc3-495a-ba4e-781117226ecb; athena_short_visit_id=017b276d-5eb5-413f-9032-cee908e784c5:1751284482; XSRF-TOKEN=af9d94e6ec67fce7fe6e7d11ea8a0b62e76b484987eed61cb06fe8f632494925; SHOP_SESSION_TOKEN=34ce855c-9c83-48cc-8704-88ea95baa9b9; _dyjsession=g5vdirklttoj3eq5jfvdustksqut67pb; dy_fs_page=en.sleepcountry.ca; checkout_continuity_service=f9c2ce35-dc82-4c8e-872f-5b4ef9ff8b34; tracker_device=f9c2ce35-dc82-4c8e-872f-5b4ef9ff8b34; _dyid=1360087325440375558; _dy_geo=IN.AS.IN_GJ.IN_GJ_Ahmedabad; _dy_df_geo=India..Ahmedabad; __zlcmid=1SPnjEXcrAYbas4; lastVisitedCategory=326; __cf_bm=SUfqmaB6YjPGOoRt9w65MrItJuxEcNWzNqOr0cMNxR4-1751286839-1.0.1.1-1DSwKMDIwz.1jyJkA_iBAGS5dVRvQhYOajywQvpLDEf3A7IUMCjBxEKWorMvGmtHjMwjbwKOhpeNexIqI7LX32bYeOn_d933HdmeiuAMIBM; _dyid_server=1360087325440375558; _dy_soct=1751287380!2463870.0'2528150.0'2921347.-2892'2934550.-2882!; _dy_toffset=0; Shopper-Pref=13AC298D1404C64DC32DA97C890C5CA67971AAA6-1751892184379-x%7B%22cur%22%3A%22CAD%22%2C%22funcConsent%22%3Atrue%7D",
    }

    params = {
        'searchid': '3681749',
        'search_query': '',
    }

    p_response = requests.get(
        p_url,
        params=params,
        headers=headers,
    )

    p_content = html.fromstring(p_response.content)

    try:
        name=''.join(p_content.xpath('//section[@class="pdp_name"]/h1/text()'))
    except:
        name = ''

    try:
        price=''.join(p_content.xpath('//div[@class="price-detail"]//span[@id="price_withoutTax"]/@data-sale-price'))
    except:
        price=''

    try:
        rating=''.join(p_content.xpath('//div[@class="bv_avgRating_component_container notranslate"]/text()'))
    except:
        rating=''
    data = {
        'url': p_url,
        'name': name,
        'price': price
    }
    make_csv(data)