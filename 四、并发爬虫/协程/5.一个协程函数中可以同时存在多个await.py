import asyncio

async def others():
    print('start')
    await asyncio.sleep(2)
    print('end')
    return '返回值'

async def func():
    print('执行协程函数内部代码')
    # 遇到IO操作，挂起该协程。当IO操作完成后再继续往下执行
    # 当前协程挂起时，事件循环可以执行其他协程
    response_1=await others()
    print('response_1的IO操作结果为：',response_1)

    response_2=await others()
    print('response_2的IO操作结果为：',response_2)

# python3.6的写法
# loop=asyncio.get_event_loop()
# loop.run_until_complete(func())

# python3.7及以上写法
asyncio.run(func())
