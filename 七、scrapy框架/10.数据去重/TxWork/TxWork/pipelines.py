from itemadapter import ItemAdapter
import pymysql
import json


class TxworkPipeline:
    def open_spider(self, spider):
        # 在爬虫启动时建立数据库连接和游标
        self.mysql_client = pymysql.connect(host='localhost', port=3306, user='root', password='123456', database='py_spider')
        self.cursor = self.mysql_client.cursor()
        # 创建表
        self.create_table()

    def process_item(self, item, spider):
        sql = """insert into tx_info(title, address, experience, skill, recruit) values (%s, %s, %s, %s, %s)"""
        data = (item['title'], item['address'], item['experience'], item['skill'], item['recruit'])
        try:
            self.cursor.execute(sql, data)
            self.mysql_client.commit()
            print('插入成功')
        except Exception as e:
            print('插入失败', e)
            self.mysql_client.rollback()
        return item

    def create_table(self):
        sql = """create table if not exists tx_info(
                id int primary key auto_increment,
                title varchar(255),
                address varchar(100),
                experience varchar(100),
                skill varchar(100),
                recruit text
        )"""
        try:
            self.cursor.execute(sql)
            print('表创建成功')
        except Exception as e:
            print('表创建失败:', e)

    def close_spider(self, spider):
        # 在爬虫关闭时关闭数据库连接和游标
        if hasattr(self, 'cursor'):
            self.cursor.close()
        if hasattr(self, 'mysql_client'):
            self.mysql_client.close()


class TxworkFilePipeline:
    def open_spider(self,spider):
        if spider.name=='tx_work':
            self.file=open('tx_info_json.txt','a',encoding='utf-8')

    def process_item(self, item, spider):
        if spider.name == 'tx_work':
            self.file.write(json.dumps(item,ensure_ascii=False,indent=4)+'\n')
        print('保存成功')

    def close_spider(self,spider):
        self.file.close()