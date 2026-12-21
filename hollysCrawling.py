from bs4 import BeautifulSoup
import urllib.request
import pandas as pd
import datetime

result = []
for page in range(44,47): # page 1~45 페이지
    url = f"https://www.hollys.co.kr/store/korea/korStore2.do?pageNo={page}"

    html = urllib.request.urlopen(url)
    soupHollys = BeautifulSoup(html, "html.parser")

    # print(soupHollys.prettify())

    tag_tbody = soupHollys.find("tbody")
    # print(tag_tbody)

    tag_tbody_tr = tag_tbody.find_all("tr") # -> 리스트로 반환
    print(tag_tbody_tr) # [<tr></tr>,<tr></tr>...,<tr></tr>]->총 10개

    for tr in tag_tbody_tr:
        if(len(tr.find_all("td"))<=1):
            # 등록된 지점이 없는 페이지를 만났을 때 for문 빠져나가기
            break
        tr_td_list = tr.find_all("td") # td의 리스트로 반환
        store_name = tr_td_list[1].string.strip() # 대리점 이름
        store_sido = tr_td_list[0].string.strip() # 대리점의 시도 주소
        store_address = tr_td_list[3].string.strip() # 대리점의 전체 주소
        store_phone = tr_td_list[5].string.strip() # 대리점의 전화번호
        result.append([store_name]+[store_sido]+[store_address]+[store_phone])
    # 원소 4개짜리 리스트 원소 하나가 result가 append 됨

result_df = pd.DataFrame(result, columns=["대리점 이름","대리점 시도","대리점 주소","대리점 전화번호"])
result_df.to_csv("hollysCrawling.csv",encoding="utf-8", index=False)





