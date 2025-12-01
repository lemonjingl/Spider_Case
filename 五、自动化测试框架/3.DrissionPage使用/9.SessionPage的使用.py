"""
SessionPage只是用来发送网络请求，使用方式与requests一致
"""
from DrissionPage import SessionPage

url = "http://www.ccgp-hunan.gov.cn/mvc/getContentList.do"
data = {
    "column_code": "2",
    "title": "",
    "pub_time1": "",
    "pub_time2": "",
    "own_org": "1",
    "page": "2",
    "pageSize": "18"
}
page=SessionPage()
page.post(url,data=data)

# 打印user-agent
print(page.user_agent)

print(page.response.json())

page.close()