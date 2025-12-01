import time
import asyncio

now=lambda :time.time()

async def func():
    task_1=asyncio.ensure_future(asyncio.sleep(1))
    task_2=asyncio.ensure_future(asyncio.sleep(1))
    await task_1
    await task_2

start = now()
loop =asyncio.get_event_loop()

for i in range(5):
    loop.run_until_complete(func())
print('异步所花费的时间:%f s'%(now()-start))