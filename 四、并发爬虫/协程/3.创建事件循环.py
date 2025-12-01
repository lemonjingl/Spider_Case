import asyncio

# 异步任务1
async def work_1():
    for _ in range(5):
        print('异步任务1')
        await asyncio.sleep(2)

# 异步任务2
async def work_2():
    for _ in range(5):
        print('异步任务2')
        await asyncio.sleep(2)

# 将多个任务存放在一个列表中
tasks=[work_1(),work_2()]

# 创建获取一个事件循环
loop=asyncio.get_event_loop()

# 将任务列表放到事件循环
loop.run_until_complete(asyncio.wait(tasks))

'''
当前代码在python3.7后被asyncio.run替代。无需手动创建事件循环
'''