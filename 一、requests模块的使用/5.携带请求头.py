import requests

url="https://www.baidu.com"
header={'User-Agent': 'python-requests/2.31.0', 'Accept-Encoding': 'gzip, deflate', 'Accept': '*/*', 'Connection': 'keep-alive'}

res=requests.get(url=url,headers=header)

# 响应体
print(res.headers)
# 请求头
print(res.request.headers)

# 响应内容
print(res.text)

