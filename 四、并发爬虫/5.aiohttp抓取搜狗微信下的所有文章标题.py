import asyncio
import aiohttp
from bs4 import BeautifulSoup

async def get_sougou_info(page):
    url = f'https://weixin.sogou.com/weixin?query=python&_sug_type_=1&type=2&page={page}&ie=utf8'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'
    }
    try:
        async with aiohttp.ClientSession() as session:
            # 修正参数传递方式，将 headers 作为关键字参数传递
            async with session.get(url, headers=headers) as r:
                r.encoding = 'utf-8'  # 显式指定编码
                # 调用 r.text() 方法获取响应文本
                text = await r.text()
                soup = BeautifulSoup(text, 'lxml')
                title_list = soup.select('div[class="txt-box"] a')
                for i in title_list:
                    title = i.get_text()
                    print(title)
    except aiohttp.ClientError as e:
        print(f"请求发生错误: {e}")
    except Exception as e:
        print(f"发生其他错误: {e}")

async def main():
    tasks = [asyncio.create_task(get_sougou_info(i)) for i in range(10)]
    # 等待所有任务完成
    await asyncio.wait(tasks)

if __name__ == '__main__':
    asyncio.run(main())