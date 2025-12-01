from itemadapter import ItemAdapter
import pymongo


class DoubanPipeline:
    def open_spider(self,spider):
        self.mongo_client=pymongo.MongoClient()
        self.collections=self.mongo_client['py_spider']['250_info']

    def process_item(self, item, spider):
        try:
            # 是一个字典的子类型，但是这个子类mongo不认识，必须强转为dict父类，
            self.collections.insert_one(dict(item))
            print('保存成功')
        except Exception as e:
            print('保存失败:',e)

    def close_spider(self,spider):
        self.mongo.close()
