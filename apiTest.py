import requests
from urllib import parse

# api 요청 url
url = "https://apis.data.go.kr/B090041/openapi/service/SpcdeInfoService/"

api_key_utf8 = "cTWUGiJR%2FGRNsWP1Zvpr6EfojgF2NzRo6pzKHUXZplHewa1M8A9dkuiqnqsbVFTvix8hc8GWw4abmLFx7YB5tA%3D%3D"
api_key_decode = parse.unquote(api_key_utf8)

url_holiday = url + "getRestDeInfo"

params = {
    "ServiceKey": api_key_decode,
    "solYear": 2027,
    "numOfRows": 100,
    # "_type" : "json"
}

response = requests.get(url_holiday, params=params)

print(response.text)






