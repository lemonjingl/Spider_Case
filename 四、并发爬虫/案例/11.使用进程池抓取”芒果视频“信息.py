import requests
import pymongo
import redis
import hashlib
from concurrent.futures import ProcessPoolExecutor,as_completed

class MGTV():
    # 进程环境下链接对象需要声明成类属性
    redis_client=redis.Redis()
    mogo_client=pymongo.MongoClient(host='localhost',port=27017)
    collections=mogo_client['py_spider']['tv_info']

    def __init__(self):
        self.url='https://pianku.api.mgtv.com/rider/list/pcweb/v3?allowedRC=1&'
        self.headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

    def get_params(self):
        for page in range(6):
            params_list=[]
            params={
                    'allowedRC':'1',
                    'platform':'pcweb',
                    'channelId':'2',
                    'pn':f'{page}',
                    'pc':'80',
                    'hudong':'1',
                    '_support':'10000000',
                    'kind':'19',
                    'area':'10',
                    'year':'all',
                    'chargeInfo':'a1',
                    'sort':'c2',
                    'feature':'all',
            }
            params_list.append(params)
            return params_list

    def get_tv_info(self,params):
        res=requests.get(url=self.url,headers=self.headers,params=params)
        return res.json()

    @staticmethod
    def parse_tv_info(res):
        items=[]
        for i in res['data']['hitDocs']:
            item =dict()
            item['title']=i['title']
            item['subtitle']=i['subtitle']
            item['story']=i['story']
            items.append(item)
        return items

    # 数据去重
    @staticmethod
    def get_haslib(dict_item):
        md5=hashlib.md5()
        md5.update(str(dict_item).encode('utf-8'))
        return md5.hexdigest()

    def save_tv_info(self,items):
        for item in items:
            md5_haslib=self.get_haslib(item)
            redis_result=self.redis_client.sadd('tv:filter',md5_haslib)
            if redis_result:
                # 确保插入的数据没有 _id 字段
                # item.pop('_id', None)
                self.collections.insert_one(item)
                print('保存成功：',item)
            else:
                print('数据重复')

    def close(self):
        print('爬虫即将退出，准备关闭数据库连接')
        self.mogo_client.close()
        self.redis_client.close()


    def main(self):
        params_list=self.get_params()

        with ProcessPoolExecutor(max_workers=5) as executor:
            # 提交请求数据的任务
            future_to_params={executor.submit(self.get_tv_info,params): params for params in params_list}

            # 处理请求数据的结果
            for future in as_completed(future_to_params):
                res=future.result()
                items=self.parse_tv_info(res)
                self.save_tv_info(items)
            self.close()

if __name__ == '__main__':
    tv=MGTV()
    tv.main()