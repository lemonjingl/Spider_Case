import requests
import threading
import pymysql
import requests
import queue


class DuiTang():
    def __init__(self):
        self.url = "https://www.duitang.com/napi/blog/list/by_search/"
        self.headers = {
            "Referer": "https://www.duitang.com/category/?cat=travel&sub=%E8%A5%BF%E8%97%8F&sub2=&name=%E8%A5%BF%E8%97%8F",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
        }
        self.mysql=pymysql.connect(host='localhost',port=3306,user='root',password='123456',database='py_spider')
        self.cursor=self.mysql.cursor()

        self.parmas_queue=queue.Queue()
        self.json_queue=queue.Queue()


    def get_url(self):
        for page in range(0,3601,24):
            self.id=0
            params = {
                "include_fields": "like_count,sender,album,msg,reply_count,top_comments",
                "kw": "西藏",
                "start": f"{page}",
                "_": "1741273073344"
            }
            self.parmas_queue.put(params)

    def get_json(self):
        while True:
            params=self.parmas_queue.get()
            res = requests.get(self.url, headers=self.headers, params=params).json()
            self.json_queue.put(res)
            self.parmas_queue.task_done()

    def get_picture_info(self):
        while True:
            self.id+=1
            json_data=self.json_queue.get()
            for i in json_data['data']['object_list']:
                title=i['msg'].strip()+ f'{self.id}'
                photo_url=i['photo']['path']
                self.save_dt_info(title,photo_url)
            self.json_queue.task_done()

    def create_table(self):
        sql="""create table if not exists dutang_picture(
                id int primary  key auto_increment,
                title varchar(255),
                photo_url varchar(255) not null
        )"""
        try:
            self.cursor.execute(sql)
            print('表创建成功')
        except Exception as e:
            print('表创建失败',e)


    def save_dt_info(self,title,photo_url):
        sql="""insert into dutang_picture(title,photo_url)values(%s,%s)"""
        try:
            self.cursor.execute(sql,(title,photo_url))
            self.mysql.commit()
            print('插入成功')
        except Exception as e:
            print('插入失败',e)
            self.mysql.rollback()

    def main(self):
        self.create_table()

        thread_obj_list=[]

        t1=threading.Thread(target=self.get_url)
        t1.start()
        t1.join()

        for _ in range(3):
            t2=threading.Thread(target=self.get_json)
            thread_obj_list.append(t2)


        t3=threading.Thread(target=self.get_picture_info)
        thread_obj_list.append(t3)

        for thread_obj in thread_obj_list:
            thread_obj.daemon=True
            thread_obj.start()

        # 判断所有队列的计数器是否为0，如果为0则退出程序，否则让主线程堵塞
        for q in [self.parmas_queue,self.json_queue]:
            q.join()

        self.cursor.close()
        self.mysql.close()
        print('主线程结束')


if __name__ == '__main__':
    duiang=DuiTang()
    duiang.main()

