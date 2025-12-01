import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse


class QingTingSpider(scrapy.Spider):
    name = 'qingting'  # 爬虫名称
    allowed_domains = ['m.qingting.fm']  # 运行访问的域名
    start_urls = ['https://m.qingting.fm/rank/']  # 爬虫入口

    """用于页面数据解析的"""
    # 因为parse函数是重写了spider类的parse函数，需要补齐参数（**kwargs）
    def parse(self, response: HtmlResponse, **kwargs):
        # 获取排行榜父标签
        rank_list=response.xpath('//div[@class="rank-list"]/a')
        for rank in rank_list:
            # 使用extract_first方法直接返回数据
            rank_number = rank.xpath('./div[@class="badge"]/text()').extract_first()
            # 名字
            title = rank.xpath('.//div[@class="title"]/text()').extract_first()
            # 描述
            describe = rank.xpath('.//div[@class="desc"]/text()').extract_first()
            # 图片链接
            img_url = rank.xpath('.//img[@class="cover"]/@src').extract_first()

            # 需要将数据保存到数据库中
            # 可以将数据返回一个对象（管道），通过管道来管理数据的保存问题
            info_dict={
                'rank_number':rank_number,
                'img_url':img_url,
                'title':title,
                'desc':describe,
            }
            """
            为什么不是return而是yield返回
                1.翻页，return只能返回一条数据之后就断掉了
                2.降低内存压力（用yield生成器）
                
            解析函数中的 yield 能够传递的对象只能是：BaseItem、Request、dict、None
            """

            yield info_dict


if __name__ == '__main__':
    cmdline.execute("scrapy crawl qingting --nolog ".split())
