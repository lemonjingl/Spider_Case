"""
requests同步爬虫库：本身不支持协程环境
"""

import asyncio
import requests
from functools import partial
from bs4 import BeautifulSoup

url='https://movie.douban.com/top250?start={}&filter='
headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}


# 异步函数，用于获取电影信息
async def get_movie_info(page_num):
    # 创建一个事件循环对象
    loop=asyncio.get_running_loop()
    # 使用线程池执行 requests.get请求
    # partial 是偏函数，用于固定函数的部分参数
    res=await loop.run_in_executor(None,partial(requests.get,url.format(page_num*25),headers))
    soup = BeautifulSoup(res.text, 'lxml')
    div_list = soup.find_all('div', class_='hd')
    for title in div_list:
        print(title.get_text())
# 主函数，是哦那个asyncio并发执行多个任务
async def main():
    # 创建任务列表，每个任务对应一个页面的电影信息获取
    tasks=[asyncio.create_task(get_movie_info(i)) for i in range(10)]
    # 等待所有任务完成
    await asyncio.wait(tasks)

if __name__ == '__main__':
    # 使用asyncio.run运行主函数
    asyncio.run(main())