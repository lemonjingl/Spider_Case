import asyncio
import aiohttp

url = 'https://www.baidu.com'
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}


async def get_baidu():
    # 方法一：
    # 1.创建请求对象
    # session = aiohttp.ClientSession()

    # 2.使用请求对象发送网络请求 - get(get方法回返回一个响应对象)
    # res = await session.get(url, headers=headers)

    # 3.获取响应对象中的结果
    # 协程函数需要await来获取返回的结果
    # result = await res.text()
    # print(result)

    # 4.关闭资源
    # await session.close()
    # res.close()

    # 方法二：利用异步上下文的方式释放请求资源
    async with aiohttp.ClientSession() as session:
        async with session.get(url,headers=headers) as res:
            result=await res.text()
            print(result)

if __name__ == '__main__':
    asyncio.run(get_baidu())