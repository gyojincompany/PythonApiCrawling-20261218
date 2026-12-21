from selenium import webdriver
# 웹 브라우저를 자동으로 제어하는 라이브러리

driver = webdriver.Chrome()

driver.get("https://www.naver.com")

driver.maximize_window() # 창 최대화
print(driver.current_url) # 현재 주소 출력
print(driver.title)  # 브라우저 웹 제목 출력




