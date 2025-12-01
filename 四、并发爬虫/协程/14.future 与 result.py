import asyncio

# 使用async来定义一个协程对象
async def do_work(x):
    print('waiting:',x)
    return f'Done after {x} s'

# 获取协程对象
coroutine=do_work(3)
# 创建事件循环
loop = asyncio.get_event_loop()
# 创建task
task=loop.create_task(coroutine)

# 将协程对象加入到事件循环中
loop.run_until_complete(task)
# 直接调用task中的result()来获取返回结果
print('直接获取返回结果:',task.result())