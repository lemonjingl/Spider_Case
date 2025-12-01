import requests

url="https://www.baidu.com"

response=requests.get(url=url)

print("---状态码如下---")
print(response.status_code)

print("---bytes类型数据---")
print(response.content)

print("---str类型数据---")
print(response.text)

print("---str类型数据（utf-8）---")
print(response.content.decode())