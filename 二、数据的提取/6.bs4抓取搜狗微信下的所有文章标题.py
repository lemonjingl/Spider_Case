import requests
import certifi
from bs4 import BeautifulSoup

url = 'https://weixin.sogou.com/weixin?_sug_type_=1&type=2&query=python'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'
}
# proxy = {'http': 'http://127.0.0.1:33210'}

try:
    res = requests.get(url, headers=headers,  verify=certifi.where())
    res.raise_for_status()  # 检查请求是否成功
    soup = BeautifulSoup(res.text, 'lxml')
    title_list = soup.select('div[class="txt-box"] a')
    for i in title_list:
        title = i.get_text()
        print(title)
except requests.exceptions.RequestException as e:
    print(f"请求出错: {e}")
except Exception as e:
    print(f"发生其他错误: {e}")