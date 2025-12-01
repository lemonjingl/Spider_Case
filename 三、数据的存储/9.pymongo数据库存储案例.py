import pymongo
import requests

class AiqiyiInfo():
    def __init__(self):
        self.mongo_client=pymongo.MongoClient(host='localhost',port=27017)
        self.collection=self.mongo_client['py_spider']['AiQiYi']
        self.url='https://pcw-api.iqiyi.com/search/recommend/list?channel_id=2&data_type=1&mode=11&page_id={}&ret_num=48&session=101d987ca7d145e4a9d60b073b02d96e&three_category_id=15;must'
        self.headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

    def get_movie_info(self):
        for i in range(1,15):
            print(f'正在爬取第{i}页')
            res=requests.get(self.url.format(i),headers=self.headers).json()['data']['list']
            yield res

    def parse_movie_info(self,res):
        item=dict()
        for vedio_list in res:
            if vedio_list:
                for vedio_info in vedio_list:
                    item['name']=vedio_info ['name']
                    item['playUrl']=vedio_info ['playUrl']
                    item['description']=vedio_info ['description']
                    try:
                        self.save(item)
                    except Exception as e:
                        print('保存失败',e)
        print('保存成功')


    def save(self,item):
        if '_id' in item:
            del item['_id']  # 如果存在，删除该字段，让 MongoDB 自动生成唯一 _id
        self.collection.insert_one(item)

    def main(self):
        res=self.get_movie_info()
        self.parse_movie_info(res)
        # 程序完成后关闭数据库链接
        self.mongo_client.close()


if __name__=='__main__':
    a=AiqiyiInfo()
    a.main()