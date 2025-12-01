import time

from DrissionPage import ChromiumPage
from DrissionPage.common import By

# 创建浏览器对象
page=ChromiumPage()

# 打开网页
page.get('https://movie.douban.com/top250')

div_list=page.eles((By.XPATH,'//*[@id="content"]/div/div[1]/ol/li'))
for div in div_list:
    movie_name=div.ele((By.XPATH,'.//div[@class="hd"]/a/span')).text
    # 获取属性的方法，attr:获取指定的属性值；attrs:返回这个标签的所有属性
    href=div.ele((By.XPATH,'.//div[@class="hd"]/a')).attr('href')

    # 返回定位的标签的所有属性值
    movie_all_attr=div.ele((By.XPATH,'.//div[@class="pic"]/a/img')).attrs
    print(movie_name)
    print(href)
    print(movie_all_attr)

time.sleep(2)
page.quit()

"""
获取标签中的文本直接使用element对象中提供的text方法
获取标签中的属性直接使用element对象中提供的attr方法

补充：获取标签中的所有属性值直接使用element对象中提供的attrs方法
"""
