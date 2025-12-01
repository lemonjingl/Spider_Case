import requests

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/54.0.2840.99 Safari/537.36"}

url = 'https://www.baidu.com/s?'

# url中包含了请求参数，所以此时无需params
# url='https://www.baidu.com/s?wd=python'
response = requests.get(url, headers=headers,params={'wd':'python'})

print("请求的URL：", response.url)
response.encoding='utf-8'
print("响应内容如下：", response.text)