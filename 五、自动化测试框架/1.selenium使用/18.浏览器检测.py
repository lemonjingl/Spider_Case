import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

url = 'https://bot.sannysoft.com/'

# 正确实例化 ChromeOptions 对象
options = webdriver.ChromeOptions()
options.add_argument('--disable-blink-features=AutomationControlled')

service = Service('D:/app/chromedriver-win64/chromedriver.exe')
browser = webdriver.Chrome(options=options, service=service)
browser.get(url)

time.sleep(5)

browser.quit()