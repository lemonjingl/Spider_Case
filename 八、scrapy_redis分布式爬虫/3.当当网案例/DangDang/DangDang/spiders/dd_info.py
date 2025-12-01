import scrapy
from scrapy.http import HtmlResponse
from scrapy import cmdline
from scrapy_redis.spiders import RedisSpider

class DdInfoSpider(RedisSpider):
    name = 'dd_info'
    redis_key='dd_info:start_url'

    def parse(self, response:HtmlResponse):
        item=dict()
        li_list=response.xpath('//ul[@class="bigimg"]/li')
        for i in li_list:
            item['title']=i.xpath('./p/a/@title').extract_first()
            item['price']=i.xpath('.//span[@class="search_now_price"]/text()').extract_first()
            item['author']=i.xpath('.//p[@class="search_book_author"]/span[1]/a/text()').extract_first()
            item['publist_time']=i.xpath('.//p[@class="search_book_author"]/span[last()-1]/text()').extract_first()
            item['publish']=i.xpath('.//p[@class="search_book_author"]/span[last()]/a/text()').extract_first() if i.xpath('.//p[@class="search_book_author"]/span[last()]/a/text()') else '空'
            item['detail']=i.xpath('.//p[@class="detail"]/text()').extract_first() if i.xpath('.//p[@class="detail"]/text()') else '空'
            yield item

        if response.xpath('//li[@class="next"]/a/@href'):
            next_url=response.urljoin(response.xpath('//li[@class="next"]/a/@href').extract_first())
            print('抓取下一页:',next_url)
            yield scrapy.Request(next_url,callback=self.parse)
        else:
            print('没有下一页了')

if __name__ == '__main__':
    cmdline.execute('scrapy crawl dd_info'.split())