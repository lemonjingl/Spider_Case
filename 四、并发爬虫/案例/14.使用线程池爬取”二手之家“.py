import requests
import pymysql
import chardet # 用于判断返回的页面的编码集合，如果你请求频繁，则会返回404页面--ut-8。真正返回的页面 --gbk
from lxml import etree
from concurrent.futures import ThreadPoolExecutor,as_completed
from dbutils.pooled_db import PooledDB

class Second_hand_home():
    def __init__(self):
        self.pool=PooledDB(
            creator=pymysql,  # 使用链接数据库的模块
            maxconnections=6,  # 连接池允许的最大连接数，0和None表示无限制连接数
            mincached=2,  # 初始化时，连接池中至少创建的空闲的链接，0表示不创建
            maxcached=2,  # 链接池中最多闲置的链接，0和None不限制
            maxshared=3,  # 链接池中最多共享的链接数量，0和None表示全部共享。PS：无用，因为pymysql和mysqldb的模块都不支持共享链接
            blocking=True,  # 连接池中如果没有可用链接后，是否阻塞等待。False,不等待直接报错；True，等待直到有可用链接，再返回。
            host='127.0.0.1',
            port=3306,
            user='root',
            password='123456',
            database='py_spider',
            charset='utf8'
          )
        self.url="https://www.che168.com/wuxi/a0_0msdgscncgpi1ltocsp{}exx0/?pvareaid=102179#currengpostion"
        self.detail_url='https://cacheapigo.che168.com/CarProduct/GetParam.ashx?specid={}&'
        self.headers = {
            "referer": "https://www.che168.com/wuxi/a0_0msdgscncgpi1ltocsp3exx0/?pvareaid=102179",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
        }

    def get_specid(self,page):
        res=requests.get(self.url.format(page), headers=self.headers)
        encoding=chardet.detect(res.content)['encoding']
        if encoding == 'GB2312' or encoding == 'ISO-8859-1':
            result = res.content.decode('gbk')
        else:
            result = res.content.decode(encoding)
            print('被反爬了....')
        html=etree.HTML(result)
        spec_list=html.xpath('//*[@id="goodStartSolrQuotePriceCore0"]/ul/li')
        specid_list=[]
        for spec in spec_list:
            specid=spec.xpath('./@specid')
            if specid:
                specid_list.append(specid[0])
        return specid_list


    def get_detail_info(self,specid_list):
        if specid_list:
            for specid in specid_list:
                res=requests.get(self.detail_url.format(specid), headers=self.headers)
                content=res.json()
                title= content['result']['paramtypeitems'][0]['paramitems'][0]['value']
                price= content['result']['paramtypeitems'][0]['paramitems'][1]['value']
                brand = content['result']['paramtypeitems'][0]['paramitems'][3]['value']
                length1 = content['result']['paramtypeitems'][1]['paramitems'][0]['value']+'mm'
                breadth1 = content['result']['paramtypeitems'][1]['paramitems'][1]['value']+'mm'
                altitude1 = content['result']['paramtypeitems'][1]['paramitems'][2]['value']+'mm'
                self.save_info(title,price,brand,length1,breadth1,altitude1)

    def create_table(self):
        with self.pool.connection() as conn:
            with conn.cursor() as cursor:
                sql="""create table if not exists second_hand_info(
                    id int primary key auto_increment,
                    title varchar(255),
                    price varchar(50) ,
                    brand varchar(255),
                    length1 varchar(50),
                    breadth1 varchar(50),
                    altitude1 varchar(50)
                )"""
                try:
                    cursor.execute(sql)
                    print('表创建成功')
                except Exception as e:
                    print('表创建失败')


    def save_info(self,*args):
        with self.pool.connection() as conn:
            with conn.cursor() as cursor:
                sql="""insert into second_hand_info(title,price,brand,length1,breadth1,altitude1)values (%s,%s,%s,%s,%s,%s)"""
                try:
                    cursor.execute(sql,args)
                    conn.commit()
                    print('插入成功')
                except Exception as e:
                    print('插入失败',e)
                    conn.rollback()

    def main(self):
        with ThreadPoolExecutor(max_workers=5)as pool:
            futures=[pool.submit(self.get_specid,page) for page in range(1,200)]

            for futures in as_completed(futures):
                pool.submit(self.get_detail_info,futures.result())


if __name__ == '__main__':
    s=Second_hand_home()
    s.main()