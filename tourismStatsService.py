import datetime
import json
import urllib

import pandas as pd
import requests
from urllib.request import Request, urlopen

ServiceKey = "cTWUGiJR%2FGRNsWP1Zvpr6EfojgF2NzRo6pzKHUXZplHewa1M8A9dkuiqnqsbVFTvix8hc8GWw4abmLFx7YB5tA%3D%3D"

def main():
    print("<< 국내 입국한 외국인의 통계 데이터를 수집합니다 >>")
    nat_cd = input("원하시는 국가 코드를 입력하세요(중국 112, 일본 130, 미국 275): ")
    # 국가코드 입력 받기

    nStartYear = input("데이터를 몇 년부터 수집할까요?: ")
    nEndYear = input("데이터를 몇 년까지 수집할까요?: ")

    ed_cd = "E" # 입국코드로 고정 D->출국

    # getTourismStatsSerivce(nat_cd, ed_cd, nStartYear, nEndYear)
    jsonResult, result, natName, dataEND = getTourismStatsService(nat_cd,ed_cd, nStartYear, nEndYear)

    # 파일 json 타입으로 저장
    with open(f"{natName}_{ed_cd}_{nStartYear}_{dataEND}.json", "w", encoding="utf-8") as f:
        pass

    # 파일 csv 타입으로 저장


def getTourismStatsService(nat_cd, ed_cd, nStartYear, nEndYear):
    pass

def getTourismStatItem(yyyymm, nat_cd, ed_cd):
    service_url = "https://apis.data.go.kr/B551940/EdrcntTourismStatsService/getEdrcntTourismStatsList"
    parameters = "?_type=json" # 타입을 json타입으로 받기
    parameters = parameters + "&serviceKey="+ServiceKey # 인증키 붙이기
    parameters = parameters + "&YM=" + yyyymm # 원하는 년도
    parameters = parameters + "&NAT_CD=" + nat_cd # 국가코드
    parameters = parameters + "&ED_CD=" + ed_cd # 출입국 여부

    url = service_url + parameters # api 서버에 요청을 하는 실제 url

    responseData = getRequestUrl(url) # api 서버에 요청을 한 결과

    if(responseData == None): # 요청 실패
        return None
    else:
        return json.loads(responseData) # 결과를 json 타입으로 반환

def getRequestUrl(url):
    req = urllib.request.Request(url)
    response = urllib.request.urlopen(req)
    try:
        if response.getcode() == 200: # 200이면 ok->정상적인 요청에 대한 답변이 오면
            print(f"{datetime.datetime.now()} Url Request Success!")
            return response.read().decode("utf-8")
    except Exception as e:
        print(e)
        print(f"{datetime.datetime.now()} Error Url: {url}")
        return None


res = getTourismStatItem("202512", "130", "E")
print(res)
