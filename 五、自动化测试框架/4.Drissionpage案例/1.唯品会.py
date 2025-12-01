import json
import time
import re
import redis
import pymongo
import hashlib
from DrissionPage import ChromiumPage
from DrissionPage.common import By

class WP_info():
    def __init__(self):
        self.redis=redis.Redis()
        self.mogo_client=pymongo.MongoClient()
        self.collection=self.mogo_client['py_spider']['wp_info_dr']
        self.page=ChromiumPage()
        self.url='https://category.vip.com/suggest.php?keyword=%E7%83%A4%E7%AE%B1%E5%AE%B6%E7%94%A8&tfs_url=%2F%2Fmapi-pc.vip.com%2Fvips-mobile%2Frest%2Fshopping%2Fpc%2Fsearch%2Fproduct%2Frank&page=1'

    def get_wp_info(self):
        self.page.listen.start('vips-mobile/rest/shopping/pc/product/module/list/v2')
        self.page.get(self.url)
        for i in self.page.listen.steps():
            data=i.response.body
            info_dict=json.loads(re.findall('getMerchandiseDroplets1\((.*?),"context"',data)[0]+"}}")
            for temp in info_dict['data']['products']:
                shop_info = dict()
                shop_info['商品名称'] = temp['title']
                shop_info['商品品牌'] = temp['brandShowName']
                shop_info['商品价格'] = temp['price']['salePrice']
                self.save_wp_info(shop_info)

            next_flag=self.page.ele((By.LINK_TEXT,'下一页'))
            if next_flag:
                next_flag.click()
            else:
                print('没有下一页了')
                self.page.quit()

    # 数据去重
    @staticmethod
    def get_haslib(item):
        md5=hashlib.md5()
        md5.update(str(item).encode('utf-8'))
        return md5.hexdigest()

    def save_wp_info(self,item):
        item_has=self.get_haslib(item)
        result=self.redis.sadd('wp_info:filter',item_has)
        if result:
            # 确保插入的数据没有_id字段
            item.pop('_id',None)
            self.collection.insert_one(item)
            print('保存成功：',item)
        else:
            print('数据重复')

if __name__ == '__main__':
    wp=WP_info()
    wp.get_wp_info()