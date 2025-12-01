import os
import pymongo

class DoubanPipeline:
    mongo_client=pymongo.MongoClient()
    collections=mongo_client['py_spider']['douban_info']

    def process_item(self, item, spider):
        if item['type_']=='data':
            self.collections.insert_one(item)
            print('保存成功:',item)
        elif item['type_']=='img':
            download_path=os.getcwd()+'/douban_img/'
            if not os.path.exists(download_path):
                os.mkdir(download_path)
            title=item['title']
            img_content=item['img_content']
            with open(download_path+title+'.jpg','wb')as f:
                f.write(img_content)
                print(f'{title}:保存成功')
