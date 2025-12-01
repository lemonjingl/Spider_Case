import time
import asyncio

# 使用 async 来定义一个协程对象
async def do_work(x):
    print('waiting:',x)
    await asyncio.sleep(x) # 模拟一个IO操作
    return f'Done after {x} s'

now = lambda:time.time()
start=now()
# 获取协程对象
coroutine=do_work(3)
# 创建事件循环
loop = asyncio.get_event_loop()
# 创建task
task=loop.create_task(coroutine)
# 将协程对象加入到事件循环中
loop.run_until_complete(task)
print('task result:',task.result())
print('Time:',now()-start)