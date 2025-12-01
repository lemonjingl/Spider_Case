import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

# 创建浏览器对象
brower=webdriver.Chrome(service=service)

# 打开指定页面
brower.get('https://www.jd.com')
time.sleep(2)

brower.get('https://www.taobao.com')
time.sleep(2)

# 页面回退
brower.back()
time.sleep(3)

# 页面前进
brower.forward()
time.sleep(3)