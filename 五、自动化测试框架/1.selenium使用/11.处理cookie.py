import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

browser=webdriver.Chrome(service=service)

browser.get('https://www.baidu.com')

# for x in browser.get_cookies():
#     print(x)

# cookie的结构组织
cookie={x['name']:x['value']  for x in browser.get_cookies()}
print(cookie)

# 删除指定cookie
browser.delete_cookie('BA_HECTOR')
print(browser.get_cookies())


# 删除所有cookie
browser.delete_all_cookies()

# 自定义cookie,这时第一个键的名称必须为name
browser.add_cookie({'name':'username','value':'pangxueying'})
print(browser.get_cookies())

cookie_dic={x['name']:x['value'] for x in browser.get_cookies()}
print(cookie_dic)

# 获取指定的cookie
cookie_info=browser.get_cookie('username')
print(cookie_info)

time.sleep(2)

