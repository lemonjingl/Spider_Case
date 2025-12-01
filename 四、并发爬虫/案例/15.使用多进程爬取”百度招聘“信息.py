import requests
import pymongo
import hashlib
import redis
from multiprocessing import Process,JoinableQueue as Queue

class BuDu_recruit():
    # 进程环境下链接对象需要声明成类属性
    redis1=redis.Redis()
    mogo = pymongo.MongoClient(host='localhost', port=27017)
    collection = mogo['py_spider']['baidu_info']

    def __init__(self):
        self.url = 'https://talent.baidu.com/httservice/getPostListNew'
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36',
            'referer': 'https://talent.baidu.com/jobs/social-list?',
        }
        self.data_queue=Queue()
        self.json_queue=Queue()
        self.item_queue=Queue()

    def get_data_info(self):
        for page in range(1,30):
            data = {
                'recruitType': 'SOCIAL',
                'pageSize': '10',
                'keyWord': 'python',
                'curPage': f'{page}',
                'projectType': '',
            }
            self.data_queue.put(data)

    def get_recruit_info(self):
        while True:
            data=self.data_queue.get()
            res = requests.post(url=self.url, headers=self.headers, data=data).json()
            self.json_queue.put(res)
            self.data_queue.task_done()

    def parse_recruit_info(self):
        while True:
            res=self.json_queue.get()
            info_list=res['data']['list']
            for info in info_list:
                item=dict()
                item['education']=info['education']
                item['name']=info['name']
                item['service_condition']=info['serviceCondition']
                self.item_queue.put(item)
            self.json_queue.task_done()

    @staticmethod
    def get_haslib(item):
        md5=hashlib.md5()
        md5.update(str(item).encode('utf-8'))
        return md5.hexdigest()

    def save_recruit_info(self):
        while True:
            item=self.item_queue.get()
            value=self.get_haslib(item)
            result=self.redis1.sadd('recuit_info:filter',value)
            if result:
                self.collection.insert_one(item)
                print('插入成功')
            else:
                print('数据重复')
            self.item_queue.task_done()

    def main(self):
        p1=Process(target=self.get_data_info)
        p1.start()
        p1.join()

        process_obj_list=[]

        for _ in range(3):
            p2=Process(target=self.get_recruit_info)
            process_obj_list.append(p2)

        p3=Process(target=self.parse_recruit_info)
        process_obj_list.append(p3)

        p4=Process(target=self.save_recruit_info)
        process_obj_list.append(p4)

        for process_obj in process_obj_list:
            process_obj.daemon=True
            process_obj.start()

        for q in [self.data_queue,self.json_queue,self.item_queue]:
            q.join()

if __name__ == '__main__':
    b=BuDu_recruit()
    b.main()

