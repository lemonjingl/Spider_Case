import time
import asyncio

# 使用async 来定义一个协程对象
async def do_work(x):
    print('waiting:',x)
    await asyncio.sleep(x) # 模拟一个IO操作
    return 'Done after {}s'.format(x)

async def main():
    # 创建多个协程对象
    coroutine_1=do_work(1)
    coroutine_2=do_work(2)
    coroutine_3=do_work(3)

    tasks=[
        # 在列表中创建多个future对象
        asyncio.ensure_future(coroutine_1),
        asyncio.ensure_future(coroutine_2),
        asyncio.ensure_future(coroutine_3)
    ]

    # 用gather()方法也行
    # time_out=2 表示最多等2秒，假如time_out=None,则表示默认等到所有结果都完成
    dones,pendings=await asyncio.wait(tasks,timeout=None)

    for task in dones:
        print('task result:',task.result())

now = lambda :time.time()
start=now()
asyncio.run(main())

print('Time:',now()-start)
