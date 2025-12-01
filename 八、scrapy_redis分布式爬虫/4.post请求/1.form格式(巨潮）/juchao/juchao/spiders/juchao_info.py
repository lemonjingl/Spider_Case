import json

import scrapy
from scrapy.http import HtmlResponse,FormRequest
from scrapy_redis.spiders import RedisSpider

class JuchaoInfoSpider(RedisSpider):
    name = 'juchao_info'
    redis_key = 'juchao_info:start_form'


    def make_request_from_data(self, data):
        """
        :param data: redis传递的数据给data形式参数，接收的参数可以是（form表单、json载荷信息，url请求地址）
        :return:
        """
        # redis存储的字符串都是字节
        api_url='http://www.cninfo.com.cn/new/disclosure'
        dict_data=json.loads(data)
        form_data=dict_data.get('form_data')
        return FormRequest(api_url,formdata=form_data,callback=self.parse)

    def parse(self, response:HtmlResponse):
        print('响应信息：',response.json())