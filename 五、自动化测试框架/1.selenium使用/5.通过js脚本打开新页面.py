import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

# 1.创建浏览器对象
browser=webdriver.Chrome(service=service)

# 2.打开百度网址
browser.get('https://www.baidu.com')

time.sleep(2)

# 3.打开搜狗: 执行js脚本打开新的标签页
js='window.open("http://www.sogou.com")'
browser.execute_script(js)

time.sleep(2)

browser.quit()