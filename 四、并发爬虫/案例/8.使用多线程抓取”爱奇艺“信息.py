# title playUrl description

import requests
import pymongo
import threading
from fake_useragent import UserAgent
from queue import Queue

ua=UserAgent()


class AiQiYi_Info():
    def __init__(self):
        self.mongo_client=pymongo.MongoClient(host='localhost',port=27017)
        self.collection=self.mongo_client['py_spider']['AiQiYi_info']
        self.api_url='https://pcw-api.iqiyi.com/search/recommend/list?channel_id=2&data_type=1&mode=11&page_id={}&ret_num=48&session=4add98a45400dbbaf9c51312d0bb2a5f&three_category_id=15;must'
        self.headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

        # 创建队列
        self.url_queue=Queue()
        self.json_queue=Queue()
        self.dict_queue=Queue()

    def get_url(self):
        for page in range(10):
            self.url_queue.put(self.api_url.format(page))

    def get_response(self):
        while True:
            url=self.url_queue.get()
            res=requests.get(url=url,headers=self.headers)
            self.json_queue.put(res.json())
            self.url_queue.task_done()

    def parse_vedio_info(self):
        while True:
            data=self.json_queue.get()['data']['list']
            for i in data:
                item = dict()
                item['title']=i['name']
                item['playUrl']=i['playUrl']
                item['description']=i['description']
                self.dict_queue.put(item)
            self.json_queue.task_done()

    def save_vedio_info(self):
        while True:
            item = self.dict_queue.get()
            if item is None:
                break
            try:
                # 移除手动设置的 _id 字段
                if '_id' in item:
                    del item['_id']
                self.collection.insert_one(item)
                print(f"插入成功： {item}")
            except Exception as e:
                print(f"插入失败： {e}")
            self.dict_queue.task_done()

    def main(self):
        # 初始化线程对象列表
        thread_obj_list=[]

        # 有限循环任务无需使用守护线程，直接启动即可
        t_url=threading.Thread(target=self.get_url)
        t_url.start()
        t_url.join()

        # 创建发送请求的线程对象并加入到线程对象列表中
        for _ in range(3):
            t_get_json = threading.Thread(target=self.get_response)
            thread_obj_list.append(t_get_json)

        # 创建数据提取的线程对象并加入到线程对象列表中
        t_parse_info=threading.Thread(target=self.parse_vedio_info)
        thread_obj_list.append(t_parse_info)

        # 创建保存数据的线程对象并加入到线程对象列表中
        t_save_info=threading.Thread(target=self.save_vedio_info)
        thread_obj_list.append(t_save_info)

        # 循环线程列表设置线程对象为守护线程并启动
        for t_obj in thread_obj_list:
            t_obj.daemon=True
            t_obj.start()

        # 判断所有队列中的计数器是否为零，如果为零则退出程序，否则让主线程堵塞
        for q in [self.url_queue,self.json_queue,self.dict_queue]:
            q.join()
        print('主线程结束')


if __name__ == '__main__':
    a=AiQiYi_Info()
    a.main()