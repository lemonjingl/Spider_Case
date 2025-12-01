import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

service=Service('D:/app/chromedriver-win64/chromedriver.exe')

# 1.创建浏览器实例
browser=webdriver.Chrome(service=service)

# 2.打开淘宝
browser.get('http://login.taobao.com')
time.sleep(2)

# 打开搜狗
js='window.open("http://www.sogou.com")'
browser.execute_script(js)
time.sleep(2)

# 打开必应
js="window.open('http://www.bing.com')"
browser.execute_script(js)
time.sleep(2)

# 打印当前所有标签页的窗口句柄
print(browser.window_handles)

for handle in browser.window_handles:
    browser.switch_to.window(handle)
    print("句柄：{},页面标题：{}".format(handle,browser.title))

for handle in browser.window_handles:
    browser.switch_to.window(handle)
    # 通过页面标题或URL来定位
    if('搜狗' in browser.title) or('sogou.com' in browser.current_url):
        print('已经切换到搜狗页面：',handle)
        time.sleep(2)
        browser.close()#关闭搜狗标签页
    elif('必应' in browser.title) or ('bing.com' in browser.current_url):
        print('已切换到必应页面:',handle)
        time.sleep(2)
    else:
        print('已经切换到淘宝页面：',handle)
        time.sleep(2)

print(browser.window_handles)

browser.quit()
