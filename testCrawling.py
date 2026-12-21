from bs4 import BeautifulSoup

html = open("test.html",'r', encoding="utf-8")
# txt 파일로 불러오기



soup = BeautifulSoup(html, "html.parser")
# html tag를 인식하는 파일로 변환

print(soup.prettify()) # 태그별로 들여쓰기 된 상태로 출력

# 태그 파싱 연습
print(soup.h1)

print(soup.div)
print("---------------------------")
print(soup.ul) # 첫 번째 ul 크롤링, 두 번째 ul X
print("---------------------------")
print(soup.li)
print("=============================")

print(soup.find_all("ul"))
# html 내의 ul 태그를 모두 가져오기->리스트로 반환
print("---------------------------")
print(soup.find_all("li"))
print("---------------------------")

tag_a = soup.a
print(tag_a)

print(tag_a.attrs)
print(tag_a["href"]) # a 태그의 속성인 href의 값만 출력
print(tag_a["class"]) # a 태그의 클래스 값만 출력->리스트로 반환
print("---------------------------")
print(soup.find("ul",attrs={"class":"section"}))
# ul 태그 중에 클래스가 section 인 값만 가져오기
print("---------------------------")
print(soup.find(id="title").string.strip())
# soup 파일 내에서 id값 찾은 후에 텍스트 값만 가져오기->반드시 strip()으로 공백 제거
print("---------------------------")
ul_section = soup.select("div.top>ul.section")
print(ul_section)
li_list = soup.select("div.top>ul.section>li")
print(li_list)

for li in li_list:
    print(li.a.string.strip())




