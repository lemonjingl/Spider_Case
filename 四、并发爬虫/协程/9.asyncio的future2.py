import asyncio

async def set_after(fut):
    await asyncio.sleep(2)
    fut.set_result('666')

async def main():
    # 获取当前事件循环
    loop = asyncio.get_running_loop()
    # 创建一个任务（future对象），什么也不干
    fut=loop.create_future()
    # 等待任务最终结果，没有结果则会一直等待下去
    # 手动设置future的最终结果，那样fut就可以结束了
    await loop.create_task(set_after(fut))
    data=await fut # 等待future对象获取最终结果，否则一直等待下去
    print(data)

asyncio.run(main())