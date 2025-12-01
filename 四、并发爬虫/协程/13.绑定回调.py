import asyncio

# 使用async 来定义一个协程对象
async def do_work(x):
    print('waiting:',x)
    return 'Done after {} s'.format(x)

# 获取协程对象
coroutine=do_work(3)
# 创建事件循环
loop=asyncio.get_event_loop()
# 创建task
task=loop.create_task(coroutine)


# 给任务添加回调函数
def callback(future):
    print('callback:',future.result())

task.add_done_callback(callback)

# 将协程对象加入到事件循环中
loop.run_until_complete(task)