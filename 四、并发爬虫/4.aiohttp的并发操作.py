import asyncio
import aiohttp

# 回调函数：任务完成后打印返回结果
def download_completed_callback(test_obj):
    print('下载的内容为：',test_obj.result())

async def baidu():
    print('百度爬虫')
    url='https://www.baidu.com'
    async with aiohttp.ClientSession()as session:
        async with session.get(url) as r:
            return await r.text()

async def sougou():
    print('搜狗爬虫')
    url='https://www.sogou.com'
    async with aiohttp.ClientSession()as session:
        async with session.get(url) as r:
            return await r.text()

async def jingdou():
    print('京东爬虫')
    url='https://www.jd.com'
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as r:
            return await r.text()
async def main():
    # 创建多个Task,且添加回调函数
    task_baidu=asyncio.create_task(baidu())
    task_baidu.add_done_callback(download_completed_callback)

    task_sougou=asyncio.create_task(sougou())
    task_sougou.add_done_callback(download_completed_callback)

    task_jingdou=asyncio.create_task(jingdou())
    task_jingdou.add_done_callback(download_completed_callback)

    tasks=[task_baidu,task_sougou,task_jingdou]
    # 等待下载
    await asyncio.wait(tasks)

if __name__ == '__main__':
    asyncio.run(main())