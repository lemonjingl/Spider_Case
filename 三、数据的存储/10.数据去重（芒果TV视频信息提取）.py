import requests
import pymongo
import redis
import hashlib

class MangGuoInfo():
    def __init__(self):
        self.mongo_client=pymongo.MongoClient(host='localhost',port=27017)
        self.collection=self.mongo_client['MangGuo_TV']['movie_info']
        self.redis_client=redis.Redis()
        self.url='https://pianku.api.mgtv.com/rider/list/pcweb/v3?allowedRC=1&platform=pcweb&channelId=2&pn={}&pc=80&hudong=1&_support=10000000&kind=3003&area=10&year=all&feature=all&chargeInfo=a1&sort=c2'
        self.headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

    def get_movie_info(self):
        for i in range(1,15):
            print(f'正在爬取第{i}页')
            res=requests.get(url=self.url.format(i),headers=self.headers).json()
            yield res['data']['hitDocs']

    def parse_movie_info(self,res):
        for movie_list in res:
            if movie_list:
                item=dict()
                for movie_info in movie_list:
                    item['title']=movie_info['title']
                    item['subtitle']=movie_info['subtitle']
                    item['story']=movie_info['story']
                    self.save(item)
    @staticmethod
    def get_md5(value):
        # md5方法只能接收字节数据
        # 计算哈希值，哈希值是唯一的，哈希值长度为32位
        md5_hash=hashlib.md5(str(value).encode('utf-8')).hexdigest()
        return md5_hash

    def save(self,item):
        value=self.get_md5(item)
        # 当前返回的是redis是否成功保存md5数据，保存成功result=1，保存失败：result=0
        result=self.redis_client.sadd('movie:filter',value)
        if result:
            # 确保插入的数据没有 _id 字段
            item.pop('_id', None)
            self.collection.insert_one(item)
            print(item)
            print('保存成功')
        else:
            print('数据重复...')

    def main(self):
        res=self.get_movie_info()
        self.parse_movie_info(res)


if __name__=='__main__':
    m=MangGuoInfo()
    m.main()