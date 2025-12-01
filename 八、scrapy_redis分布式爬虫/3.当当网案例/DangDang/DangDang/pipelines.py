from itemadapter import ItemAdapter
import pymysql

class DangdangPipeline:
    def open_spider(self,spider):
        if spider.name=='dd_info':
            self.mysql_client=pymysql.connect(host='localhost',port=3306,user='root',password='123456',database='py_spider')
            self.cursor=self.mysql_client.cursor()
            self.create_table()

    def create_table(self):
        sql="""
            create table if not exists dd_info(
            id int primary key auto_increment,
            title varchar(225),
            price varchar(20),
            author varchar(50),
            publist_time varchar(30),
            publish varchar(100),
            detail text
            )
        """
        try:
            self.cursor.execute(sql)
            print('表创建成功')
        except Exception as e:
            print('表创建失败',e)

    def process_item(self, item, spider):
        if spider.name == 'dd_info':
            sql = """INSERT INTO dd_info(id,title,price,author,publist_time,publish,detail) 
                        values (%s,%s, %s, %s, %s, %s, %s)"""
            try:
                self.cursor.execute(sql,(0,item['title'],item['price'],item['author'],item['publist_time'],item['publish'],item['detail']))
                self.mysql_client.commit()
                print('插入成功')
            except Exception as e:
                print('插入失败',e)
                self.mysql_client.rollback()
            return item

    def close_spider(self, spider):
        self.mysql_client.close()