import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

# 创建浏览器对象
browser=webdriver.Chrome(service=service)

# 创建等待操作对象
wait_obj=WebDriverWait(browser,10)

# 打开网页
browser.get('https://www.jd.com')

browser.maximize_window()

# 等待页面输入框加载完成
# EC.presence_of_element_located()
# EC.presence_of_all_elements_located()
search_input=wait_obj.until(EC.presence_of_element_located((By.ID,'key')))
search_input.send_keys('口红')
time.sleep(3)


# 点击
search_button=wait_obj.until(EC.presence_of_element_located((By.XPATH,'//*[@id="search"]/div/div[2]/button')))
search_button.click()

time.sleep(2)

browser.quit()