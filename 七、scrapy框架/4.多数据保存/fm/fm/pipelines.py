import pymongo
import os

class FmPipeline:
    mogo_client = pymongo.MongoClient()
    collections = mogo_client['py_spider']['fm_info']

    # 尽量不要用这种方式释放数据库资源
    def __del__(self):
        self.mogo_client.close()
        print('数据库已关闭...')

    # 管道类必须在settings中完成注册
    def process_item(self, item, spider):
        type_=item.get('type_')
        if type_=='text':
            self.collections.insert_one(item)
            print('保存成功:',item)
        elif type_=='image':
            # getcwd()函数获取到当前目录的路径
            download_path=os.getcwd()+'/download_images/'
            if not os.path.exists(download_path):
                os.mkdir(download_path)
            image_name=item.get('image_name')
            image_content=item.get('image_content')
            with open(download_path+image_name,'wb')as f:
                f.write(image_content)
                print(f'{image_name}：保存成功')
        else:
            print('数据类型不符合规定...')