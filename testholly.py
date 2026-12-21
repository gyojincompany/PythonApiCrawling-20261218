from bs4 import BeautifulSoup
import urllib.request
import pandas as pd
import datetime

url = f"https://www.hollys.co.kr/store/korea/korStore2.do?pageNo={46}"

html = urllib.request.urlopen(url)
soupHollys = BeautifulSoup(html, "html.parser")

# print(soupHollys.prettify())

tag_tbody = soupHollys.find("tbody")
# print(tag_tbody)

tag_tbody_tr = tag_tbody.find_all("tr") # -> 리스트로 반환
# print(tag_tbody_tr) # [<tr>대리점1개</tr>,<tr>대리점2개</tr>...,<tr></tr>]->총 10개

print("--------------------------------")
print(len(tag_tbody_tr[0].find_all("td")))
# 정상적인 페이지->6개
# 등록 정보가 없는 페이지->1

# for tr in tag_tbody_tr:
#     # if(len(tr) <= 3): # 등록된 지점이 없는 페이지를 만났을 때 for문 빠져나가기
#     #     break
#
#     tr_td_list = tr.find_all("td") # td의 리스트로 반환
#     store_name = tr_td_list[1].string.strip() # 대리점 이름
#     store_sido = tr_td_list[0].string.strip() # 대리점의 시도 주소
#     store_address = tr_td_list[3].string.strip() # 대리점의 전체 주소
#     store_phone = tr_td_list[5].string.strip() # 대리점의 전화번호
    # result.append([store_name]+[store_sido]+[store_address]+[store_phone])