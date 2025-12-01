import time
from DrissionPage import ChromiumPage

# 创建浏览器对象
page=ChromiumPage()

# 打开页面
page.get('https://www.baidu.com')

# element=page.ele('xpath://input[@id="abc"]')
# 在规定时间内定位到指定标签，如果标签不存在且超出最大等待时间则返回一个布尔值（False）
element=page.wait.eles_loaded('xpath://input[@id="abc"]',timeout=3)
print(element)

page.quit()


"""
标签等待：wait.eles_loaded
    如果标签在规定时间内被定位则返回True,否则返回False
    
    eles_loaded:可以等待单个标签页可以等待多个标签
"""