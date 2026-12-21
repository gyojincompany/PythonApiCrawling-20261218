import datetime
import json
import urllib
from textwrap import indent

import pandas as pd
import requests
from urllib.request import Request, urlopen

ServiceKey = "cTWUGiJR%2FGRNsWP1Zvpr6EfojgF2NzRo6pzKHUXZplHewa1M8A9dkuiqnqsbVFTvix8hc8GWw4abmLFx7YB5tA%3D%3D"

def main():
    print("<< 국내 입국한 외국인의 통계 데이터를 수집합니다 >>")
    nat_cd = input("원하시는 국가 코드를 입력하세요(중국 112, 일본 130, 미국 275): ")
    # 국가코드 입력 받기

    nStartYear = input("데이터를 몇 년부터 수집할까요?: ") # 2025
    nEndYear = input("데이터를 몇 년까지 수집할까요?: ") # 2026

    ed_cd = "E" # 입국코드로 고정 D->출국

    # getTourismStatsSerivce(nat_cd, ed_cd, nStartYear, nEndYear)
    jsonResult, result, natName, ed, dataEND = getTourismStatsService(nat_cd,ed_cd, nStartYear, nEndYear)

    # 파일 json 타입으로 저장
    with open(f"{natName}_{ed}_{nStartYear}_{dataEND}.json", "w", encoding="utf-8") as f:
        jsonFile = json.dumps(jsonResult, indent=4, ensure_ascii=False)
        f.write(jsonFile)

    # 파일 csv 타입으로 저장->json파일을 dataframe 형식으로 변환->csv
    columns = ["입국자국가","국가코드","입국연월","입국자수"]
    result_df = pd.DataFrame(result, columns=columns)
    result_df.to_csv(f"{natName}_{ed}_{nStartYear}_{dataEND}.csv", index=False, encoding="utf-8")



def getTourismStatsService(nat_cd, ed_cd, nStartYear, nEndYear):
    jsonResult = []
    result = []
    nEndYear = int(nEndYear)
    nStartYear = int(nStartYear)
    # 사용자 2022, 2025년 입력->2022년 1월~2025년 12월
    for year in range(nStartYear, nEndYear+1): # 2022~2025
        for month in range(1, 13): # 1,2,3,4,~ 12
            # yyyymm = "{0}{1:0>2}".format(str(year), str(month))
            yyyymm = f"{year}{month:02d}"
            # 1,2,3..처럼 한자리 숫자를 01, 02, 03.. 0이 앞에 붙은 두자리 숫자열로 바꾸기
            jsonData = getTourismStatItem(yyyymm, nat_cd, ed_cd)
            # print(json.dumps(jsonData, ensure_ascii=False, indent=4))

            if jsonData["response"]["body"]["items"] == '': # 참->통계자료가 없는 월
                dataEND = f"{year}{month-1:02d}"
                print(f"데이터 없음!!\n제공되는 통계 데이터는 {year}년 {month-1}월 까지입니다.")
                break

            # 국가 한글 이름
            natName = jsonData["response"]["body"]["items"]["item"]["natKorNm"]
            natName = natName.replace(" ", "") # 나라 이름 가운데 들어가 있는 공백 제거
            num = jsonData["response"]["body"]["items"]["item"]["num"] # 입국 관광객 숫자
            jsonResult.append({"natName":natName, "nat_cd":nat_cd,
                "yyyymm":yyyymm, "visit_cnt":num})
            result.append([natName,nat_cd,yyyymm,num])
            ed = jsonData["response"]["body"]["items"]["item"]["ed"]
            print("--------------------------------")
            print(f"{year}년 {month}월 출력 중....")
            print("--------------------------------")

    return (jsonResult, result, natName, ed, dataEND)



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


# res = getTourismStatItem("202611", "130", "E")
# print(res)

# getTourismStatsService("130", "E", 2022, 2025)

# 본 파일을 실행하면 main() 함수가 호출됨
if __name__ == "__main__":
    main()
