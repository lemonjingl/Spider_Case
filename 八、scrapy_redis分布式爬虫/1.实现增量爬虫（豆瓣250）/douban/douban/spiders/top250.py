import scrapy
from scrapy.http import HtmlResponse
from scrapy import cmdline

class Top250Spider(scrapy.Spider):
    name = 'top250'
    def start_requests(self):
        for page in range(0,11):
            url=f'https://movie.douban.com/top250?start={page*25}&filter='
            yield scrapy.Request(url)

    def parse(self, response:HtmlResponse,**kwargs):
        li_list = response.xpath('//ol[@class="grid_view"]/li')
        for li in li_list:
            title = li.xpath('.//span[@class="title"]/text()').extract_first()
            score = li.xpath('.//span[@class="rating_num"]/text()').extract_first()
            review_number = li.xpath('./div/div[2]/div[2]/div/span[4]/text()').extract_first()
            img_url = li.xpath('./div/div[1]/a/img/@src').extract_first()
            item = {
                'type_': 'data',
                'title': title,
                'score': score,
                'review_number': review_number,
                'img_url': img_url
            }
            yield item
            yield scrapy.Request(img_url, callback=self.parse_img, cb_kwargs={'title': title})

    def parse_img(self,response,title):
            item = {
                'type_': 'img',
                'title': title,
                'img_content': response.body
            }
            yield item


if __name__ == '__main__':
    cmdline.execute('scrapy crawl top250'.split())

    """
    总结：
        当启动项目之后暂停会在redis中创建两个key:request / dupfilter
            request表示暂未请求的请求对象
            dupfilter表示已经请求过的请求对象
    """