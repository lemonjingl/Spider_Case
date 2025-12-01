import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

# 创建浏览器对象
driver=webdriver.Chrome(service=service)

# 打开网页
driver.get('https://36kr.com/')

# 绝对定位
# js_code="window.scrollTo(0,2000)"
# driver.execute_script(js_code)

# 相对定位  window.scrollBy
for page in range(1,10):
    driver.execute_script(f"window.scrollBy(0,{page*100})")

time.sleep(3)