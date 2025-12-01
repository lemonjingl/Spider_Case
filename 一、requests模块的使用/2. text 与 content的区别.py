import requests

"""
● response.text 
  ○ 类型：str
  ○ 解码类型：requests模块根据HTTP头部对响应的编码推测文本编码类型
  ○ 修改编码方式：response.encoding = 'gbk'
● response.content 
  ○ 类型：bytes
  ○ 解码类型：没有指定
  ○ 修改解码方式：response.content.decode('utf-8')
  
获取网页源码的通用方式：
response.encoding="utf-8"
response.content.decode('utf-8')
response.text
"""

r=requests.get(url="https://www.baidu.com")
print("------requests一般能根据响应自动解码-------")
print(r.text)

print("------如果不能解析出想要的真实数据，可以通过设置解码方式------")
r.encoding='utf-8'
print(r.text)