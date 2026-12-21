from bs4 import BeautifulSoup
import urllib.request
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

options = Options()
    # 인증서 오류 해결
options.accept_insecure_certs = True
driver = webdriver.Chrome(options=options)
driver.get("https://www.coffeebeankorea.com/store/store.asp")

html = driver.page_source

soupBean = BeautifulSoup(html, "html.parser")

find_id = soupBean.find(id="newStoreListUL")
print(find_id.li)
li_html = find_id.li

li_a_html = li_html.a
print(li_a_html["href"]) # javascript:storePop2('410');

href = li_a_html["href"]
store_num = href.split("'") # [javascript:storePop2(, 410, )]
print(store_num[1])
