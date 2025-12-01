import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse,JsonRequest
import json
import time

class WinshangSpider(scrapy.Spider):
    name = 'winshang'

    def start_requests(self):
        url = "http://www.winshangdata.com/wsapi/brand/getBigdataList3_4"
        for _ in range(1,8):
            data = {
                "orderBy":"1",
                "pageNum":f'{_}',
                "pageSize":60,
            }
            yield JsonRequest(url,data=data)

    def parse(self, response:HtmlResponse,**kwargs):
        brandId_list=[]
        for i in response.json()['data']['list']:
            brandId_list.append(i['brandId'])

        url = "http://www.winshangdata.com/wsapi/brand/getBigdataBrandExpandDemand"
        for i in brandId_list:
            data = {
                "brandId": f"{i}"
            }
            yield JsonRequest(url,data=data,callback=self.parse_detail_info)

    def parse_detail_info(self,response:HtmlResponse):

        res = response.json()
        # 标题、创建时间、开店方式、合作期限、面积要求
        title = res['data']['brandName']
        create_date = res['data']['createDate']
        open_method = res['data']['kaiDianMode']
        cooperation_period = str(res['data']['qiXian_Min']) + '-' + str(res['data']['qiXian_Max']) + '年'
        area_requirement = str(res['data']['mianJi_Min']) + '-' + str(res['data']['mianJi_Max']) + '平方米'
        item=dict()
        item['title']=title
        item['create_date']=create_date
        item['open_method']=open_method
        item['cooperation_period']=cooperation_period
        item['area_requirement']=area_requirement

        yield item


if __name__ == '__main__':
    cmdline.execute('scrapy crawl winshang'.split())