import time
import asyncio

now=lambda:time.time()

async def func():
    await asyncio.ensure_future(asyncio.sleep(1))
    await asyncio.ensure_future(asyncio.sleep(1))

start = now()
loop =asyncio.get_event_loop()

for i in range(5):
    loop.run_until_complete(func())
print('异步所花费的时间:%f s'%(now()-start))