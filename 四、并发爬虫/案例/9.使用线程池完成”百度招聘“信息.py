import requests
import pymysql
from dbutils.pooled_db import PooledDB
from fake_useragent import UserAgent
from concurrent.futures import ThreadPoolExecutor,as_completed

class BuDu_recruit():
    def __init__(self):
        self.pool=PooledDB(
            creator=pymysql,
            maxconnections=6,
            mincached=2,
            maxcached=5,  # 连接池中最多闲置的链接，0和None不限制
            maxshared=3,  # 链接池中最多共享的链接数量，0和None表示全部共享
            blocking=True,  # 连接池中如果没有可用的链接后，是否阻塞等待。False，不等待直接报错，等待直到有可用链接，再返回。
            host='127.0.0.1',
            port=3306,
            user='root',
            password='123456',
            database='py_spider',
            charset='utf8'
        )
        self.url='https://talent.baidu.com/httservice/getPostListNew'
        self.ua=UserAgent()
        self.headers={
            'User-Agent':self.ua.random,
            'referer':'https://talent.baidu.com/jobs/social-list?',
        }

    def get_recruit_info(self,page):
        data={
            'recruitType':'SOCIAL',
            'pageSize':'10',
            'keyWord':'python',
            'curPage':f'{page}',
            'projectType':'',
        }
        res=requests.post(url=self.url,headers=self.headers,data=data).json()
        return res

    def parse_recruit_info(self,res):
        info_list=res['data']['list']
        for info in info_list:
            education=info['education']
            name=info['name']
            service_condition=info['serviceCondition']
            self.save_recruit_info(education,name,service_condition)

    def create_table(self):
        with self.pool.connection()as conn:
            with conn.cursor()as cursor:
                sql="""
                    create table if not exists baidu_recruit_info(
                        id int primary key auto_increment,
                        educate varchar(50),
                        name varchar(200),
                        service_condition text
                    )
                """
                try:
                    cursor.execute(sql)
                    print('表创建成功')
                except Exception as e:
                    print('表创建失败',e)


    def save_recruit_info(self,education,name,server_name):
        with self.pool.connection() as conn:
            with conn.cursor()as cursor:
                sql = """insert into baidu_recruit_info(educate, name, service_condition) values (%s, %s, %s)"""
                try:
                    cursor.execute(sql,(education,name,server_name))
                    print('插入成功：',(education,name,server_name))
                    conn.commit()# 提交事务
                except pymysql.Error as e:
                    print(f'插入失败，错误代码: {e.args[0]}, 错误信息: {e.args[1]}')
                    conn.rollback()

    def main(self):
        self.create_table()
        with ThreadPoolExecutor(max_workers=5) as pool:
            futures=[pool.submit(self.get_recruit_info,page) for page in range(1,38)]
            """futures.result()方法会造成主线程堵塞需要使用as_completed转为非阻塞"""
            for future in as_completed(futures):
                pool.submit(self.parse_recruit_info,future.result())

if __name__ == '__main__':
    bd=BuDu_recruit()
    bd.main()

