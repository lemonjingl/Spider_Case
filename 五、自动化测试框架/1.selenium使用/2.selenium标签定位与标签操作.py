import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

# 1.创建浏览器实例
browser=webdriver.Chrome(service=service)

# 2.访问指定的页面
browser.get('https://www.baidu.com')

# 3.定位搜索框，并输入搜索关键词
browser.find_element(By.ID,'kw').send_keys('python')

# 4.定位百度按钮，并且点击
browser.find_element(By.ID,'su').click()

# 5.打印出网页元素
"""
返回的是浏览器渲染完成之后的html源代码数据
requests返回的response数据是没有经过浏览器渲染的
"""
print(browser.page_source)


# 退出浏览器
browser.quit()