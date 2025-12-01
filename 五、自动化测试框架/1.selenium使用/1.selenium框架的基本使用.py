import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# 指定 ChromeDriver 的路径
chrome_driver_path = 'D:/app/chromedriver-win64/chromedriver.exe'
service = Service(chrome_driver_path)

# 1.创建 Chrome 浏览器实例
browser = webdriver.Chrome(service=service)

# 2.使用浏览器对象访问指定的页面
browser.get('https://www.baidu.com')

# 3. 对访问的网站进行截图
browser.save_screenshot('百度首页.png')

# 4.让浏览器最大化
browser.maximize_window()

# 5.程序休眠，防止浏览器闪退
time.sleep(5)

# 6.使用完浏览器之后需要释放资源
"""
在没有调用quit方法时代码执行完毕浏览器也会自动退出为什么需要使用quit?
    代码执行完毕之后会被GC垃圾回收掉，内存中的数据会被清空
"""
# 释放浏览器资源
browser.quit()