import asyncio

async def others(time,name):
    print('start',name)
    await asyncio.sleep(time)
    print('end',name)
    return '返回值'+name

async def func():
    print('执行协程函数内部代码')

    # python3.6写法
    # task_1=asyncio.ensure_future(others())
    # task_2=asyncio.ensure_future(others())

    # python3.7以上版本写法
    task_1=asyncio.create_task(others(3,'task_1'))
    task_2=asyncio.create_task(others(2,'task_2'))

    response_1=await task_1
    print('task_1的IO操作结果为:',response_1)
    response_2=await task_2
    print('task_2的IO操作结果为:',response_2)

asyncio.run(func())