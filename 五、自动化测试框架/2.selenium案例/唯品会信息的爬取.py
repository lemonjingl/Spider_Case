'提取xpath的路径的时候看下与源代码是否一致，不一致就会提取不到'

import time
import pymongo
from random import randint
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException


class WP_INFO():
    def __init__(self):
        self.mogo_client = pymongo.MongoClient(host='localhost', port=27017)
        self.collections = self.mogo_client['py_spider']['wp_info']
        self.service = Service('D:/app/chromedriver-win64/chromedriver.exe')
        self.browser = webdriver.Chrome(service=self.service)

        self.cookie = {
            "mars_cid": "1741183029638_4380d0c826b4c88b508a097c966f154e",
            "mars_sid": "512f0a6248e0d82e8739a75862509058",
            "mars_pid": "0",
            "visit_id": "59D3CB50D43915B7D856B629B5E17838",
            "vip_first_visitor": "1",
            "vip_address": "%257B%2522pid%2522%253A%2522104104%2522%252C%2522cid%2522%253A%2522104104101%2522%252C%2522pname%2522%253A%2522%255Cu5e7f%255Cu4e1c%255Cu7701%2522%252C%2522cname%2522%253A%2522%255Cu5e7f%255Cu5dde%255Cu5e02%2522%257D",
            "vip_province": "104104",
            "vip_province_name": "%E5%B9%BF%E4%B8%9C%E7%9C%81",
            "vip_city_name": "%E5%B9%BF%E5%B7%9E%E5%B8%82",
            "vip_city_code": "104104101",
            "vip_wh": "VIP_NH",
            "vip_ipver": "31",
            "smidV2": "2025030521571040d1960420bab9cd71aaf718b3227650002fb36ba5051c8c0",
            "vip_access_times": "%7B%22list%22%3A1%7D",
            "_jzqco": "%7C%7C%7C%7C%7C1.167734391.1741183031133.1741183031133.1741183031133.1741183031133.1741183031133.0.0.0.1.1",
            "PASSPORT_ACCESS_TOKEN": "042B39378DB011092F3E8C35CC27C86BA6239169",
            "VipRUID": "621529163",
            "VipUID": "2195d749d4105564e4c90b025a103035",
            "VipRNAME": "ph_*****************************1bd",
            "VipLID": "0%7C1741183120%7C8c65e5",
            "VipDegree": "D1",
            "user_class": "b",
            "VipUINFO": "luc%3Ab%7Csuc%3Ab%7Cbct%3Ac_new%7Chct%3Ac_new%7Cbdts%3A0%7Cbcts%3A0%7Ckfts%3A0%7Cc10%3A0%7Crcabt%3A0%7Cp2%3A0%7Cp3%3A1%7Cp4%3A0%7Cp5%3A1%7Cul%3A3105",
            "fe_global_sync": "1",
            "pc_fdc_area_id": "104105113",
            "pc_fdc_source_ip": "1",
            "is_default_area": "1",
            "sfl_d": "0",
            ".thumbcache_f65dad1092aa9e66c73b4823b4493a2f": "VpZttk8vB7egZCrqqqWqOZmQzP4p+pQsdCdFAiSuzhAx6k5toWDCsBfVLfZkUwxcSZbtFveT4ICcQRH4epEIDQ%3D%3D",
            "tfs_fp_token": "BVpZttk8vB7egZCrqqqWqOZmQzP4p+pQsdCdFAiSuzhAx6k5toWDCsBfVLfZkUwxcSZbtFveT4ICcQRH4epEIDQ%3D%3D",
            "tfs_fp_timestamp": "1741185271339",
            "pg_session_no": "8",
            "vip_tracker_source_from": "",
            "waitlist": "%7B%22pollingId%22%3A%22FF97417B-14F0-45C4-8D96-DE8684A39849%22%2C%22pollingStamp%22%3A1741185358862%7D"
        }

    # 发送请求
    def connect_url(self):
        self.browser.get('https://category.vip.com/suggest.php?keyword=%E7%83%A4%E7%AE%B1&ff=235|12|1|1')
        for key, value in self.cookie.items():
            cookie_dic = {'name': key, 'value': value}
            self.browser.add_cookie(cookie_dic)
        # 页面刷新
        self.browser.refresh()
        time.sleep(randint(1, 3))

    # 页面滚动
    def page_scroll(self):
        for i in range(1,10):
            code_js=f'window.scrollBy(0,{i}*800)'
            self.browser.execute_script(code_js)
            time.sleep(randint(1,2))

    # 数据提取
    def parse_wp_info(self):
        self.page_scroll()

        # 浏览器中动态渲染的只有一个空格，源码中有两个空格（特别要注意这个xpath的路径）
        for div in self.browser.find_elements(By.XPATH,'//div[@class="c-goods-item  J-goods-item c-goods-item--auto-width"]'):
            title=div.find_element(By.XPATH,'.//div[2]/div[2]').text
            price=div.find_element(By.XPATH,'.//div[@class="c-goods-item__sale-price J-goods-item__sale-price"]').text
            item={
                'title':title,
                'price':price
            }
            self.save_wp_info(item)
            print('保存成功!!!!',item)
        self.next_page()

    # 数据保存
    def save_wp_info(self,item):
        self.collections.insert_one(item)

    # 翻页
    def next_page(self):
        try:
            next_button=self.browser.find_element(By.XPATH,'/html/body/div[2]/div[3]/div/div[1]/a[2]')
            if next_button:
                next_button.click()
                # 解析下一页
                self.parse_wp_info()
            else:
                self.browser.close()
        except NoSuchElementException:
            print('最后一页')
            self.browser.quit()


    def main(self):
        self.connect_url()
        self.parse_wp_info()


if __name__ == '__main__':
    wp = WP_INFO()
    wp.main()
