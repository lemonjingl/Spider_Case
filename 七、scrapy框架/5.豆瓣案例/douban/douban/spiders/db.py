import scrapy
from scrapy.http import HtmlResponse
from scrapy import cmdline
from scrapy.core import engine

class DbSpider(scrapy.Spider):
    name = 'db'
    # start_urls = ['https://movie.douban.com/top250']

    """爬取多页 ：方法二：重写start_requests方法"""
    def start_requests(self):
        for page in range(10):
            url=f'https://movie.douban.com/top250?start={page*25}&filter='
            # 默认情况下callback自动回调parse函数
            yield scrapy.Request(url)


    def parse(self, response:HtmlResponse):
        li_list=response.xpath('//ol[@class="grid_view"]/li')
        for li in li_list:
            title=li.xpath('.//span[@class="title"]/text()').extract_first()
            score=li.xpath('.//span[@class="rating_num"]/text()').extract_first()
            review_number=li.xpath('./div/div[2]/div[2]/div/span[4]/text()').extract_first()
            img_url=li.xpath('./div/div[1]/a/img/@src').extract_first()
            item={
                'type_':'data',
                'title':title,
                'score':score,
                'review_number':review_number,
                'img_url':img_url
            }
            yield item
            yield scrapy.Request(img_url,callback=self.parse_img,cb_kwargs={'title':title})

        """爬取多页 方法一："""
        # 获取下一页的链接
        # if response.xpath('.//span[@class="next"]/a/@href'):
        #     next_url=response.urljoin(response.xpath('.//span[@class="next"]/a/@href').extract_first())
        #     yield scrapy.Request(next_url,callback=self.parse)


    def parse_img(self,response:HtmlResponse,title):
        item={
            'type_':'img',
            'title':title,
            'img_content':response.body
        }
        yield item

if __name__ == '__main__':
    cmdline.execute('scrapy crawl db --nolog'.split())