import requests
import pymongo
import hashlib
import threading
from queue import Queue, Empty
from lxml import etree
from retrying import retry
from fake_useragent import UserAgent


class Dangdang_shop():
    mongo_client=pymongo.MongoClient(host='localhost',port=27017)
    collections=mongo_client['py_spider']['dangdang_shop']

    def __init__(self):
        self.ip_url='https://dps.kdlapi.com/api/getdps/?secret_id=okjr5g7i4afs0pmyp5dy&signature=28n1pzgo7k5xrsinmoj0be06zhsnz7c5&num=1&pt=1&format=text&sep=1'
        self.url='https://search.dangdang.com/?key=python&act=input&page_index=2'
        self.headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'}

        self.ip_queue=Queue()
        self.url_queue=Queue()
        self.response_queue=Queue()
        self.detail_queue=Queue()

    def get_ip(self):
        try:
            proxy_ip=requests.get(self.ip_url).text
            self.ip_queue.put(proxy_ip)
        except requests.RequestException as e:
            print(f'获取代理 IP 出错：{e}')

    def get_page_num(self):
        try:
            response=requests.get(self.url,headers=self.headers)
            html=etree.HTML(response.text)
            # 获取最大页的值
            max_page=html.xpath('//*[@id="12810"]/div[5]/div[2]/div/ul/li[last()-2]/a/text()')[0]
            if max_page:
                for page in range(1,int(max_page)+1):
                    url=f'https://search.dangdang.com/?key=python&act=input&page_index={page}'
                    self.url_queue.put(url)
        except Exception as e:
            print(f'获取分页数失败:{e}')
            self.url_queue.put(self.url)

    @retry(stop_max_attempt_number=3)
    def get_goods_list(self):
        while True:
            try:
                url=self.url_queue.get(timeout=3)
                if self.ip_queue.empty():
                    self.get_ip()
                proxy_ip=self.ip_queue.get()
                username = "d2369482553"
                password = "g3vown5s"
                proxies = {
                    "http": "http://%(user)s:%(pwd)s@%(proxy)s/" % {"user": username, "pwd": password, "proxy": proxy_ip},
                    "https": "http://%(user)s:%(pwd)s@%(proxy)s/" % {"user": username, "pwd": password, "proxy": proxy_ip}
                }

                self.headers['User-Agent']=UserAgent().random
                response=requests.get(url,headers=self.headers,proxies=proxies,timeout=5)

                self.response_queue.put(response)

                # 代理重用
                if response.status_code==200:
                    self.ip_queue.put(proxy_ip)
                self.url_queue.task_done()
            except Empty:
                break # 队列为空时退出
            except requests.RequestException as e:
                self.url_queue.task_done()

    def parse_info(self):
        while True:
            try:
                response=self.response_queue.get()
                tree = etree.HTML(response.text)
                li_list = tree.xpath("//ul[@class='bigimg']/li")
                for li in li_list:
                    item = {}
                    goods_name = li.xpath("./a/@title")
                    goods_price = li.xpath("p[@class='price']/span[1]/text()")
                    item['goods_name'] = goods_name[0] if goods_name else '空'
                    item['goods_price'] = goods_price[0] if goods_price else '空'
                    print(item)
                    self.detail_queue.put(item)
                self.response_queue.task_done()
            except Empty:
                break   # 队列为空时退出
            except Exception as e:
                print('解析失败')
                self.response_queue.task_done()

    def save_info(self):
        while True:
            detail=self.detail_queue.get()
            self.collections.insert_one(detail)
            print('数据保存成功:',detail)
            self.detail_queue.task_done()

    def main(self):
        # 生产者
        self.get_page_num()

        # 消费者
        thread_list=list()
        for _ in range(5):
            thread_obj=threading.Thread(target=self.get_goods_list)
            thread_list.append(thread_obj)

        for _ in range(5):
            thread_obj=threading.Thread(target=self.parse_info)
            thread_list.append(thread_obj)

        save_thread=threading.Thread(target=self.save_info)
        thread_list.append(save_thread)

        for item in thread_list:
            item.daemon=True
            item.start()

        for queue in [self.url_queue,self.detail_queue,self.response_queue]:
            queue.join()

if __name__ == '__main__':
    shop=Dangdang_shop()
    shop.main()



