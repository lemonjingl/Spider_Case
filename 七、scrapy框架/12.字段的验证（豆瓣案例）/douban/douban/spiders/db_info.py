import scrapy
from scrapy.http import HtmlResponse
from ..items import DoubanItem # 如果通过当前方式完成导入则必须使用终端命令的方式启动


class DbInfoSpider(scrapy.Spider):
    name = 'db_info'

    def start_requests(self):
        for page in range(0,11):
            url=f'https://movie.douban.com/top250?start={page*25}&filter='
            yield scrapy.Request(url)

    def parse(self, response):
        item=DoubanItem()
        li_list = response.xpath('//ol[@class="grid_view"]/li')
        for li in li_list:
            item['title'] = li.xpath('.//span[@class="title"]/text()').extract_first()
            item['score'] = li.xpath('.//span[@class="rating_num"]/text()').extract_first()
            item['review_number'] = li.xpath('./div/div[2]/div[2]/div/span[4]/text()').extract_first()
            item['img_url']= li.xpath('./div/div[1]/a/img/@src').extract_first()
            yield item

