import time
from DrissionPage.common import By
from DrissionPage import ChromiumPage

# 1.创建浏览器对象(无需单独下载浏览器驱动文件)
broswer=ChromiumPage()

# 2.使用浏览对象访问指定页面
broswer.get('https://www.baidu.com')

# 3.浏览器窗口最大化
broswer.set.window.max()

# 4.定位元素,使用By完成标签定位时需要传递元组
"""
在drissionpage框架中发送搜索关键字不是send_keys而是input
"""
# 定位方式一：
# broswer.ele((By.ID,'kw')).input('python')
# broswer.ele((By.ID,'su')).click()

# 定位方式二：
broswer.ele('xpath://input[@id="kw"]').input('java')
broswer.ele('xpath://input[@id="su"]').click()

time.sleep(5)

# 5.关闭浏览器
broswer.quit()