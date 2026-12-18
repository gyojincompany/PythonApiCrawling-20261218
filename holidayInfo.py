import requests
from urllib import parse
import pandas as pd
from datetime import datetime
from bs4 import BeautifulSoup

def get_holiday(year):
    url = "https://apis.data.go.kr/B090041/openapi/service/SpcdeInfoService/"

    api_key_utf8 = "cTWUGiJR%2FGRNsWP1Zvpr6EfojgF2NzRo6pzKHUXZplHewa1M8A9dkuiqnqsbVFTvix8hc8GWw4abmLFx7YB5tA%3D%3D"
    api_key_decode = parse.unquote(api_key_utf8)

    url_holiday = url + "getRestDeInfo"

    params = {
        "ServiceKey": api_key_decode,
        "solYear": year,
        "numOfRows": 100,
        # "_type" : "json"
    }

    response = requests.get(url_holiday, params=params)
    xml = BeautifulSoup(response.text, "lxml")
    items = xml.find("items")
    # print(items)

    temp = ["월","화","수","목","금","토","일"]

    item_list = []
    for item in items:
        day = datetime.strptime(item.find("locdate").text.strip(), "%Y%m%d")
        item_dict = {
            "이름":item.find("datename").text.strip(),
            "날짜":day,
            "요일":temp[day.weekday()] # 월요일 0, 화요일 1.... 일요일 6
        }
        item_list.append(item_dict)


    df = pd.DataFrame(item_list)

    return df

print(get_holiday(2027))






