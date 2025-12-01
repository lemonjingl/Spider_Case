import os
from DrissionPage import SessionPage


class DuiTang():
    def __init__(self):
        self.page=SessionPage()
        self.url='https://www.duitang.com/napi/blog/list/by_search/?include_fields=like_count%2Csender%2Calbum%2Cmsg%2Creply_count%2Ctop_comments&kw=%E8%A5%BF%E8%97%8F&start={}&_=1741290275231'

    def get_json(self,save_path):
        for i in range(0,300,24):
            self.page.get(self.url.format(i))
            json_data =self.page.response.json()
            for i in json_data['data']['object_list']:
                photo_url=i['photo']['path']
                self.page.download.add(photo_url,save_path)
                print(f'{photo_url}保存成功')

if __name__ == '__main__':
    save_path='./西藏照片/'
    os.makedirs(save_path,exist_ok=True)
    d=DuiTang()
    d.get_json(save_path)
