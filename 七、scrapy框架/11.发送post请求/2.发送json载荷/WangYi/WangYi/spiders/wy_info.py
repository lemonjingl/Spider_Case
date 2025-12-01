import scrapy
from scrapy.http import HtmlResponse,JsonRequest
from scrapy import cmdline

class WyInfoSpider(scrapy.Spider):
    name = 'wy_info'

    def start_requests(self):
        url = "https://hr.163.com/api/hr163/position/queryPage"
        for page in range(1,14):
            data = {
                "currentPage": page,
                "pageSize": 10
            }
            yield JsonRequest(url,data=data)

    def parse(self, response:HtmlResponse):
        print(response.json())


if __name__ == '__main__':
    cmdline.execute('scrapy crawl wy_info'.split())