# 1.获取事件循环
import asyncio
loop = asyncio.get_event_loop()  # 获取当前事件循环

# 2.提交协程任务
async def my_coroutine():
    await asyncio.sleep(1)
    print("Done!")

loop.run_until_complete(my_coroutine())  # 运行至完成



# 3.关闭事件循环
loop.close()  # 清理资源（现代Python通常自动管理）