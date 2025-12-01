import scrapy
from scrapy.http import HtmlResponse
from scrapy import cmdline
# 改变1，使用了RedisSpider类
from scrapy_redis.spiders import RedisSpider


class Top250Spider(RedisSpider):
    name = 'top250'

    # 改变2，去掉了 start_requests方法,继承了RedisSpider类之后需要在redis数据库中上传你要访问的url:redis_key
    redis_key = 'top250:start_urls'

    def parse(self, response:HtmlResponse):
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
            if response.xpath('//span[@class="next"]/link/@href'):
                next_url=response.urljoin(response.xpath('//span[@class="next"]/link/@href').extract_first())
                print('开始抓取下一页')
                yield scrapy.Request(next_url,callback=self.parse)
            else:
                print('已经全部抓取完')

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
        如果需要将豆瓣项目转为分布式
            1.需要将原有的spider替换成redisSpider类：
            2.当爬虫类被替换之后，原有的start_requests方法无法使用（翻页使用获取“下一页的链接”进行请求）
            3.继承了RedisSpider类之后需要在redis数据库中上传你要访问的url:redis_key（本质上是一个基于redis的列表）
            4.需要自己编辑一个上传的url的脚本
            5.需要在setting中设置scrapy-redis的配置项（可以直接复制）
    """