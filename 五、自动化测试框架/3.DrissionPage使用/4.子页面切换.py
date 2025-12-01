"""
在drissionpage框架中操作iframe无需切入
"""

import time
from DrissionPage import ChromiumPage
from DrissionPage.common import By

# 创建浏览器对象
page=ChromiumPage()

# 打开页面
page.get('https://www.douban.com/')

# 点击“密码登录”
page.ele((By.CLASS_NAME,'account-tab-account')).click()
# 输入账号
page.ele((By.ID,'username')).input('121014')
# 输入密码
page.ele((By.ID,'password')).input('pangxueying')
# 点击 登录
page.ele((By.LINK_TEXT,'登录豆瓣')).click()

time.sleep(3)
page.quit()



