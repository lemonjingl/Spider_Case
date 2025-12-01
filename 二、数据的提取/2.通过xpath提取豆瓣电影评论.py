import requests
from lxml import etree

# 1.通过requests发送请求获取豆瓣返回的内容
url='https://movie.douban.com/subject/1292052/comments?status=P'

headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

res=requests.get(url,headers=headers)

# 2. 将返回的内容通过etree.HTML转换为Element对象
html=etree.HTML(res.text)

# 3. 对Element对象使用XPath提取数据
comment=html.xpath("//span[@class='short']//text()")

for i in comment:
    print(i)
