import scrapy
from scrapy.http import HtmlResponse
from scrapy import cmdline

class CnInfoSpider(scrapy.Spider):
    name = 'cn_info'
    # allowed_domains = ['www.cninfo.com.cn']
    # start_urls = ['http://www.cninfo.com.cn/']

    # 重写start_requests方法
    def start_requests(self):
        url = "http://www.cninfo.com.cn/new/disclosure"
        for i in range(1,14):
            data = {
                "column": "szse_latest",
                "pageNum": f"{i}",
                "pageSize": "30",
                "sortName": " ",
                "sortType": " ",
                "clusterFlag": "true"
            }
            yield scrapy.FormRequest(url,formdata=data,dont_filter=False)

    def parse(self, response:HtmlResponse):
        print(response.json())

if __name__ == '__main__':
    cmdline.execute('scrapy crawl cn_info'.split())