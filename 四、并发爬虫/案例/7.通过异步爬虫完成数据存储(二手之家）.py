import redis
import chardet  # 用于判断返回的页面的编码集合，如果你请求频繁，则会返回404页面--ut-8。真正返回的页面 --gbk
import aiohttp
import asyncio
import aiomysql
import hashlib
from lxml import etree
from fake_useragent import UserAgent


class CarInfo():
    redis_client=redis.Redis()

    def __init__(self):
        self.url = 'https://www.che168.com/china/a0_0msdgscncgpi1ltocsp{}exf4x0/?pvareaid=102179#currengpostion'
        self.detail_url = 'https://cacheapigo.che168.com/CarProduct/GetParam.ashx?specid={}'
        self.ua = UserAgent()


    def __del__(self):
        print('redis数据库连接即将关闭...')
        self.redis_client.close()

    async def get_car_specid(self, page, session,pool):
        headers = {'User-Agent': self.ua.random}
        async with session.get(self.url.format(page), headers=headers)as r:
            content = await r.read()
            encoding = chardet.detect(content)['encoding']
            if encoding == 'GB2312' or encoding == 'ISO-8859-1':
                result = content.decode('gbk')

            else:
                result = content.decode(encoding)
                print('被反爬了....')
            html = etree.HTML(result)
            specid_list = html.xpath('//ul[@class="viewlist_ul"]/li/@specid')
            if specid_list:
                tasks = [asyncio.create_task(self.get_car_info(specid, session,pool)) for specid in specid_list]
                await asyncio.wait(tasks)
            else:
                print('id为空')

    async def get_car_info(self, specid, session,pool):
        headers = {'User-Agent': self.ua.random}
        async with session.get(url=self.detail_url.format(specid), headers=headers)as r:
            content = await r.json()
            if content['result']['paramtypeitems']:
                item = dict()
                item['name'] = content['result']['paramtypeitems'][0]['paramitems'][0]['value']
                item['price'] = content['result']['paramtypeitems'][0]['paramitems'][1]['value']
                item['brand'] = content['result']['paramtypeitems'][0]['paramitems'][3]['value']
                item['length'] = content['result']['paramtypeitems'][1]['paramitems'][0]['value']
                item['breadth'] = content['result']['paramtypeitems'][1]['paramitems'][1]['value']
                item['altitude'] = content['result']['paramtypeitems'][1]['paramitems'][2]['value']
                await self.save_car_info(item,pool)

    # 数据去重
    @staticmethod
    def hashlib(item_dict):
        md5=hashlib.md5()
        md5.update(str(item_dict).encode('utf-8'))
        return md5.hexdigest()

    # 保存数据
    async def save_car_info(self,item,pool):
        async with pool.acquire()as conn:
            async with conn.cursor() as cursor:
                md5_hash=self.hashlib(item)
                # sadd 方法的返回值是一个整数，表示实际添加到集合中的新成员的数量。如果元素已经存在于集合中，sadd 方法不会重复添加，返回值为 0；如果元素是新添加到集合中的，返回值为 1。
                redis_result=self.redis_client.sadd('car:filter',md5_hash)
                if redis_result:
                    sql="""insert into car_info(id,name,price,brand,length,breadth,altitude)values (%s,%s,%s,%s,%s,%s,%s)"""
                    try:
                        await cursor.execute(sql,(0,item['name'],item['price'],item['brand'],item['length'],item['breadth'],item['altitude']))
                        await conn.commit()
                        print('插入成功',item)
                    except Exception as e:
                        print('插入失败',e)
                else:
                    print('数据重复...')

    async def main(self):
        async with aiomysql.create_pool(user='root',password='123456',db='py_spider')as pool:
            async with pool.acquire() as conn:
                async with conn.cursor()as cursor:
                    sql= """
                            create table car_info(
                                id int primary key auto_increment,
                                name varchar(100),
                                price varchar(100),
                                brand varchar(100),
                                length varchar(100),
                                breadth varchar(100),
                                altitude varchar(100)
                            )
                        """
                    # 在异步代码中必须先要检测表是否存在，直接使用if not 语句无效
                    check_table_query="show tables like 'car_info'"
                    result=await cursor.execute(check_table_query)# 如果表存在返回1，不存在返回0
                    if not result:
                        await cursor.execute(sql)

            async with  aiohttp.ClientSession() as session:
                tasks = [asyncio.create_task(self.get_car_specid(i, session,pool)) for i in range(10)]
                await asyncio.wait(tasks)


if __name__ == '__main__':
    car = CarInfo()
    asyncio.run(car.main())
