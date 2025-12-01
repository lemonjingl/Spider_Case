import json

import scrapy
from scrapy.http import HtmlResponse,JsonRequest
from scrapy_redis.spiders import RedisSpider

class WyInfoSpider(RedisSpider):
    name = 'wy_info'
    redis_key="wy_info:start_form"

    def make_request_from_data(self, data):
        api_url='https://hr.163.com/api/hr163/position/queryPage'
        data_dict=json.loads(data)
        form_data=data_dict.get('json_data')
        print('载荷信息：',form_data)
        return JsonRequest(api_url,data=form_data,callback=self.parse)

    def parse(self, response:HtmlResponse,**kwargs):
        print('响应信息',response.json())
