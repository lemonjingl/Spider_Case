import asyncio
import requests


async def download_image(url):
    # 发送网络请求下载图片
    print('开始下载:',url)
    loop = asyncio.get_running_loop()
    # request不支持异步，使用线程池来辅助实现
    future=loop.run_in_executor(None,requests.get,url)
    res=await future
    print('下载完成')
    # 图片保存
    file_name=url.rsplit('/')[-1]
    with open(file_name,'wb') as f:
        f.write(res.content)

if __name__ == '__main__':
    url_list = [
        'http://pic.bizhi360.com/bbpic/98/10798.jpg',
        'http://pic.bizhi360.com/bbpic/92/10792.jpg',
        'http://pic.bizhi360.com/bbpic/86/10386.jpg'
    ]

    loop = asyncio.get_event_loop()

    # 使用事件循环对象批量创建task对象
    tasks = [loop.create_task(download_image(url)) for url in url_list]
    loop.run_until_complete(asyncio.wait(tasks))