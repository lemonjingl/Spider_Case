import aiomysql
import asyncio

async def get_tx_work():
    # # 1.创建数据库链接对象
    # db=await aiomysql.connect(host='localhost',port=3306,user='root',password='123456',db='py_spider')
    #
    # # 2.创建游标对象
    # cursor=await db.cursor()
    #
    # # 3.查询数据
    # sql='select * from tx_work'
    #
    # await cursor.execute(sql)
    # result=await cursor.fetchall()
    # print(result)
    #
    # # 4.关闭资源
    # await cursor.close()
    # db.close()

    # 方法二：利用异步上下文的方式释放请求资源
    async with aiomysql.connect(host='localhost',port=3306,user='root',password='123456',db='py_spider')as db:
        async with db.cursor()as cursor:
            await cursor.execute('select * from tx_work;')
            result=await cursor.fetchall()
            print(result)

if __name__ == '__main__':
    asyncio.run(get_tx_work())

