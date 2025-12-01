import requests

headers = {
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 13_2_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.0.3 Mobile/15E148 Safari/604.1"
}

# allow_redirects=False 可以取消重定向
res = requests.get("http://www.baidu.com", headers=headers,allow_redirects=False)
print(res.status_code)
print(res.url)

print("历史请求过程信息：")
print(res.history)
for one_info in res.history:
    print(one_info.status_code, one_info.url, one_info.headers)

print("\n\n最后一次的请求信息：")
print(res.status_code, res.url, res.headers)

