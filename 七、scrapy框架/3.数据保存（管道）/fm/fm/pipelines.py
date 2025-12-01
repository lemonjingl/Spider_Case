import pymongo

class FmPipeline:
    mogo_client = pymongo.MongoClient()
    collections = mogo_client['py_spider']['fm_info']

    # 尽量不要用这种方式释放数据库资源
    def __del__(self):
        self.mogo_client.close()
        print('数据库已关闭...')

    # 管道类必须在settings中完成注册
    def process_item(self, item, spider):
        self.collections.insert_one(item)
        print('保存成功:',item)

