import requests
import pymongo
import redis
import hashlib
from multiprocessing import Process,JoinableQueue as Queue


class MGTV():
    # 进程环境下链接对象需要声明成类属性
    redis_client=redis.Redis()
    mogo_client=pymongo.MongoClient(host='localhost',port=27017)
    collections=mogo_client['py_spider']['tv_info']

    def __init__(self):
        self.url='https://pianku.api.mgtv.com/rider/list/pcweb/v3?allowedRC=1&'
        self.headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}
        self.params_queue=Queue()
        self.json_queue=Queue()
        self.dict_queue=Queue()

    def get_params(self):
        for page in range(6):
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
            self.params_queue.put(params)

    def get_tv_info(self):
        while True:
            params=self.params_queue.get()
            res=requests.get(url=self.url,headers=self.headers,params=params)
            self.json_queue.put(res.json())
            self.params_queue.task_done()

    def parse_tv_info(self):
        while True:
            tv_json=self.json_queue.get()
            for i in tv_json['data']['hitDocs']:
                item = dict()
                item['title']=i['title']
                item['subtitle']=i['subtitle']
                item['story']=i['story']
                self.dict_queue.put(item)
            self.json_queue.task_done()

    # 数据去重
    @staticmethod
    def get_haslib(dict_item):
        md5=hashlib.md5()
        md5.update(str(dict_item).encode('utf-8'))
        return md5.hexdigest()

    def save_tv_info(self):
        while True:
            item=self.dict_queue.get()
            md5_haslib=self.get_haslib(item)
            redis_result=self.redis_client.sadd('tv:filter',md5_haslib)
            if redis_result:
                # 确保插入的数据没有 _id 字段
                # item.pop('_id', None)
                self.collections.insert_one(item)
                print('保存成功：',item)
            else:
                print('数据重复')
            self.dict_queue.task_done()

    def close(self):
        print('爬虫即将退出，准备关闭数据库连接')
        self.mogo_client.close()
        self.redis_client.close()


    def main(self):
        process_list=[]

        get_params=Process(target=self.get_params)
        get_params.start()

        for _ in range(3):
            get_tv_info=Process(target=self.get_tv_info)
            process_list.append(get_tv_info)

        parse_tv_info=Process(target=self.parse_tv_info)
        process_list.append(parse_tv_info)

        save_tv_info=Process(target=self.save_tv_info)
        process_list.append(save_tv_info)

        for process_obj in process_list:
            process_obj.daemon=True
            process_obj.start()

        # 让主进程等待有限任务执行完毕后解堵塞
        get_params.join()

        # 如果队列中的任务没有完成则放在住进程退出
        for q in [self.params_queue,self.json_queue,self.dict_queue]:
            q.join()

        self.close()



if __name__ == '__main__':
    tv=MGTV()
    tv.main()