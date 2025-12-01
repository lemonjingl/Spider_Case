import asyncio
import aiohttp

url = 'https://www.baidu.com'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}


async def get_baidu():
    # 方法二：利用异步上下文的方式释放请求资源
    async with aiohttp.ClientSession() as session:
        async with session.get(url,headers=headers) as res:
            result=await res.text()
            return result

if __name__ == '__main__':
    asyncio.run(get_baidu())
