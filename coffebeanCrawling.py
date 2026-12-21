from selenium import webdriver
from bs4 import BeautifulSoup
import time
from selenium.webdriver.chrome.options import Options
import pandas as pd

options = Options()
    # 인증서 오류 해결
options.accept_insecure_certs = True
driver = webdriver.Chrome(options=options)
driver.get("https://www.coffeebeankorea.com/store/store.asp")

html_num = driver.page_source

soupBean = BeautifulSoup(html_num, "html.parser")

find_id = soupBean.find(id="newStoreListUL")

li_html = find_id.li

li_a_html = li_html.a

href = li_a_html["href"]
store_num = href.split("'") # [javascript:storePop2(, 410, )]
store_num = int(store_num[1]) # 410->마지막 매장의 자바스크립트 번호

result = []

for i in range(400, store_num+1):

    options = Options()
    # 인증서 오류 해결
    options.accept_insecure_certs = True
    driver = webdriver.Chrome(options=options)
    driver.get("https://www.coffeebeankorea.com/store/store.asp")
    driver.execute_script(f"storePop2({i})")
    time.sleep(1) # 정보가 뜨기까지 1초 대기
    try:
        html = driver.page_source
        soup1 = BeautifulSoup(html,"html.parser")
        # print(soup1.prettify())

        store_name = soup1.select("div.store_txt>h2") # 매장 이름
        # print(store_name[0].string)
        store_name = store_name[0].string # 매장 이름만 출력

        store_info = soup1.select("div.store_txt > table.store_table > tbody > tr > td")
        print(store_info[2])

        store_address_list = list(store_info[2])

        print(store_address_list[0])
        store_address = store_address_list[0] # 매장 주소

        store_phone = store_info[3].string.strip() # 매장 전화번호
        print(store_phone)

        result.append([store_name]+[store_address]+[store_phone])
    except:
        print(f"{i}번 매장은 없는 매장입니다.")
        continue

# print(result)

df = pd.DataFrame(result, columns=["매장이름","매장주소","매장전화번호"])
df.to_csv("coffebeanCrawling.csv", index=True, encoding="utf-8", mode="w")






