import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

# 1.创建浏览器对象
browser=webdriver.Chrome(service=service)

# 2.打开百度网址
browser.get('https://www.baidu.com')

time.sleep(3)

# 3.打开京东
browser.get("https://jd.com")

time.sleep(3)

# 4.关闭浏览器
browser.quit()

