import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse


class QingtingSpider(scrapy.Spider):
    name = 'qingting'  # 爬虫名称
    allowed_domains = ['m.qingting.fm']  # 运行访问的域名
    start_urls = ['https://m.qingting.fm/rank/']  # 爬虫入口

    """用于页面数据解析的"""
    # 因为parse函数是重写了spider类的parse函数，需要补齐参数（**kwargs）
    def parse(self, response: HtmlResponse, **kwargs):
        # 获取排行榜父标签
        rank_list=response.xpath('//div[@class="rank-list"]/a')
        for rank in rank_list:
            # 方法一：
            # 排名
            # rank_number=rank.xpath('./div[@class="badge"]/text()')[0]
            # # 名字
            # title=rank.xpath('.//div[@class="title"]/text()')[0]
            # # 描述
            # describe=rank.xpath('.//div[@class="desc"]/text()')[0]
            # # 图片链接
            # img_url=rank.xpath('.//img[@class="cover"]/@src')[0]

            # 方法二：
            # 没有索引下标取值的情况下返回的是一个列表，并且列表中的元素是一个对象，extract可以将元素对象转为数据
            rank_number = rank.xpath('./div[@class="badge"]/text()').extract()
            # 名字
            title = rank.xpath('.//div[@class="title"]/text()').extract()
            # 描述
            describe = rank.xpath('.//div[@class="desc"]/text()').extract()
            # 图片链接
            img_url = rank.xpath('.//img[@class="cover"]/@src').extract()

            # 方法三：
            # 使用extract_first方法直接返回数据
            rank_number = rank.xpath('./div[@class="badge"]/text()').extract_first()
            # 名字
            title = rank.xpath('.//div[@class="title"]/text()').extract_first()
            # 描述
            describe = rank.xpath('.//div[@class="desc"]/text()').extract_first()
            # 图片链接
            img_url = rank.xpath('.//img[@class="cover"]/@src').extract_first()

            print(rank_number)
            print(title)
            print(describe)
            print(img_url)


if __name__ == '__main__':
    cmdline.execute("scrapy crawl qingting --nolog ".split())

    """
    scrapy 中的response对象直接支持xpath语法，解析返回的数据是一个列表，列表中的元素是Selector对象
        有三种方式直接返回数据
            1.元素下标取值可以直接拿到数据
            2.通过extract将对象转为数据并通过元素下标获取数据
            3.通过extract_first直接返回数据本身
            4.通过get方法直接返回数据本身
    """