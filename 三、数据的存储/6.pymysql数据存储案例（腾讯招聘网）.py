import requests
import pymysql
# 网址：https://careers.tencent.com/search.html?query=at_1,at_2&keyword=python
class SaveTxWork():

    def __init__(self):
        self.url = 'https://careers.tencent.com/tencentcareer/api/post/Query?timestamp=1740891587275&countryId=&cityId=&bgIds=&productId=&categoryId=&parentCategoryId=&attrId=1,2&keyword=python&pageIndex={}&pageSize=10&language=zh-cn&area=cn'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

        self.db=pymysql.connect(host='localhost',user='root',password='123456',db='py_spider')
        self.cursor=self.db.cursor()

    def get_work_info(self):
        for page in range(1,15):
            res=requests.get(self.url.format(page),headers=self.headers).json()
            print(f'正在抓取第{page}页面')
            yield res['Data']['Posts']


    def create_table(self):
        sql="""
        create table if not exists tx_work(
            id int primary key auto_increment,
            work_name varchar(100) not null,
            country_name varchar(100),
            city_name varchar(100),
            work_desc text
        );
        """
        try:
            self.cursor.execute(sql)
            print('数据表创建成功')
        except Exception as e:
            print('数据表创建失败：',e)

    def insert_table(self,*args):

        sql="""insert into tx_work(id,work_name,country_name,city_name,work_desc) values (%s,%s,%s,%s,%s)"""
        try:
            self.cursor.execute(sql,args)
            self.db.commit()
            print('数据插入成功')
        except Exception as e:
            self.db.rollback()  # 回滚事务
            print('数据插入失败:',e)

    def main(self):
        self.create_table()
        all_work_generator_object=self.get_work_info()
        work_id=0
        for work_info_list in all_work_generator_object:
            if work_info_list:
                for work_info in work_info_list:
                    work_name = work_info['RecruitPostName']
                    country_name =  work_info['CountryName']
                    city_name =  work_info['LocationName']
                    work_desc =  work_info['Responsibility']
                    self.insert_table(work_id,work_name,country_name,city_name,work_desc)
            else:
                print('数据为空')
                continue
        # 任务完成后关闭数据库连接
        self.db.close()

if __name__=='__main__':
    tx_work=SaveTxWork()
    tx_work.main()





