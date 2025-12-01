import re

from bs4 import BeautifulSoup

html = """
<html><head><title>The Dormouse's story</title></head>
<body>
<p class="title" name="dromouse"><b>The Dormouse's story</b></p>
<p class="story">Once upon a time there were three little sisters; and their names were
<a href="http://example.com/elsie" class="sister" id="link1">Elsie</a>,
<a href="http://example.com/lacie" class="sister" id="link2">Lacie</a> and
<a href="http://example.com/tillie" class="sister" id="link3">Tillie</a>;
and they lived at the bottom of a well.</p>
<p class="story">...</p>
"""

# 创建Beautiful Soup对象
soup=BeautifulSoup(html,'lxml')

# 格式化输出html代码
# print(soup.prettify())

# 一、name参数
# 1.根据标签名搜索标签
ret1=soup.find_all('a')
print(ret1)

# 2.传递正则表达式
for i in soup.find_all(re.compile('^b')):
    print(i.name)

# 3.传递一个列表
ret3=soup.find_all(['a','b'])
print(ret3)

# 二、attrs参数：可以根据标签属性搜索对应标签
ret4=soup.find_all(attrs={'class':'title'})
print(ret4)
ret4=soup.find_all(class_='sister')
print(ret4)

# 查询id属性为link2的标签
ret5=soup.find_all(id='link2')
print(ret5)

# 三、string参数：通过string参数可以搜索文档中的字符串内容，与name参数的可选值一样，string参数接受字符串、正则表达式、列表
ret6=soup.find_all(string='Elsie')
print(ret6)

ret7=soup.find_all(string=['Tillie','Elisie','Lacie'])
print(ret7)

ret8=soup.find_all(string=re.compile('Dormouse'))
print(ret8)

"""
find 的用法与 find_all 一样，区别在于find 返回第一个符合匹配结果，find_all则返回所有匹配结果的列表。
"""