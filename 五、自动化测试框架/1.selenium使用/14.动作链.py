import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ActionChains

"""
在一个页面中嵌入了一个子页面 selenium 无法直接识别子页面中的标签元素,需要切入到子页面
"""

service=Service('D:/app/chromedriver-win64/chromedriver.exe')
browser=webdriver.Chrome(service=service)

browser.get('http://www.runoob.com/try/try.php?filename=jqueryui-api-droppable')

iframe=browser.find_element(By.ID,'iframeResult')
#切入子页面
browser.switch_to.frame(iframe)

source=browser.find_element(By.ID,'draggable')
target=browser.find_element(By.ID,'droppable')

# 创建动作链对象
actions=ActionChains(browser)
actions.drag_and_drop(source,target)

# 执行动作链
actions.perform()

time.sleep(3)

browser.quit()

"""
子页面切入：
    1.定位iframe标签
    2.切入到iframe标签内部
    switch_to.frame

动作链对象
    actions=ActionChains(driver)
    drag_and_drop
"""