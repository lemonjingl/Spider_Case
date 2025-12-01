import asyncio

class AsyncContextManager:
    def __init__(self,con=None):
        self.conn=conn

    async def do_something(self):
        # 异步读取数据库操作
        return '模拟增删改查数据库并返回操作结果...'

    async def __aenter__(self):
        self.conn=await  asyncio.sleep(1)
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """
        with语句运行结束之后触发此方法的运行
        exc_type:如果抛出异常，这里获取异常类型
        exc_val:如果抛出异常，这里显示异常内容
        exc_tb:如果抛出异常，这里显示所在位置，traceback
        """
        # 异步关闭数据库连接
        await asyncio.sleep(1)

    async def func():
        async with AsyncContextManager() as fp:
            result = await fp.do_something()
            print(result)

    loop = asyncio.get_event_loop()
    loop.run_until_complete(func())
