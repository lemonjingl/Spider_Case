# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import pymysql

class WinShangPipeline:
    def open_spider(self,spider):
        self.db = pymysql.connect(host='localhost', user='root', password='123456', db='py_spider')
        self.cursor = self.db.cursor()
        # 创建表
        self.create_table()

    def process_item(self, item, spider):
        sql = """insert into winshang1(title,create_date,open_method,cooperation_period,area_requirement) values (%s,%s,%s,%s,%s)"""
        try:
            self.cursor.execute(sql, (item['title'],item['create_date'],item['open_method'],item['cooperation_period'],item['area_requirement']))
            self.db.commit()
            print('数据插入成功')
        except Exception as e:
            self.db.rollback()
            print('数据插入失败:', e)
        return item

    def create_table(self):
        sql="""create table if not exists winshang1(
            title varchar(100),
            create_date varchar(100),
            open_method varchar(50),
            cooperation_period varchar(100),
            area_requirement varchar(100)
        )"""
        try:
            self.cursor.execute(sql)
            print('表创建成功')
        except Exception as e:
            print(f'表创建失败,{e}')

    def close_spider(self):
        self.cursor.close()
        self.db.close()