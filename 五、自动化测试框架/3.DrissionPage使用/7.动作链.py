import time
from DrissionPage.common import By
from DrissionPage import  ChromiumPage

# 创建浏览器对象
page=ChromiumPage()

# 打开页面
url='http://www.runoob.com/try/try.php?filename=jqueryui-api-droppable'
page.get(url)

source=page.ele((By.ID,'draggable'))
target=page.ele((By.ID,'droppable'))

page.actions.hold(source).release(target)
time.sleep(5)

page.quit()