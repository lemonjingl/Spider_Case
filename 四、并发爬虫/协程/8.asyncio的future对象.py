import asyncio

async def main():
    # 获取当前事件循环
    loop = asyncio.get_running_loop() # python3.7以后
    # 创建一个任务（future对象），什么也不干
    fut = loop.create_future()
    # await会等待任务最终结果，没有结果则会一直等待下去
    await fut

asyncio.run(main())