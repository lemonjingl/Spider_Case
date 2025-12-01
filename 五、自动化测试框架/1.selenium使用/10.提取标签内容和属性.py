import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service

service=Service('D:/app/chromedriver-win64/chromedriver.exe')
browser=webdriver.Chrome(service=service)

browser.get('https://movie.douban.com/top250')

li_list=browser.find_elements(By.XPATH,'//*[@id="content"]/div/div[1]/ol/li[1]')

for li in li_list:
    a_href=li.find_element(By.XPATH,'.//div[@class="pic"]/a')
    # 获取标签属性
    href=a_href.get_attribute('href')
    print(href)

    # 获取标签文本信息
    movie_name=li.find_element(By.XPATH,'.//div[@class="hd"]/a/span')
    name=movie_name.text
    print(name)

"""
get_attribute:根据定位的element对象并调用方法获取标签属性
text:根据定位的element对象并调用方法获取标签文本
"""
time.sleep(3)



