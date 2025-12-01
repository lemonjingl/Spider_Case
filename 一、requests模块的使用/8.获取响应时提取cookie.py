import requests

url='https://www.baidu.com'

# 发送请求，获取response
res=requests.get(url)
print(type(res.cookies))

# 使用方法从cookiejar中提取数据
cookies=requests.utils.dict_from_cookiejar(res.cookies)
print(cookies)
