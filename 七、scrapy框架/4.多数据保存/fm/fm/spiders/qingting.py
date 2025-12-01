import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse


class QingTingSpider(scrapy.Spider):
    name = 'qingting'  # 爬虫名称
    # 注意点: 当前图片域名与蜻蜓FM域名不一致，需要将访问的域名这一行注释掉
    # allowed_domains = ['m.qingting.fm']  # 运行访问的域名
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
                'type_':'text',
                'rank_number':rank_number,
                'img_url':img_url,
                'title':title,
                'desc':describe,
            }
            print(info_dict)
            """
            解析函数中的 yield 能够传递的对象只能是：BaseItem、Request、dict、None
            """
            yield info_dict

            # 在请求图片资源时建议检查请求白名单
            yield scrapy.Request(img_url,callback=self.parse_image,cb_kwargs={'image_name':title})

    # 回调函数：组织图片的数据结构
    def parse_image(self,response:HtmlResponse,image_name):
        yield{
            'type_':'image',
            'image_name':image_name+'.png',
            'image_content':response.body
        }

if __name__ == '__main__':
    cmdline.execute("scrapy crawl qingting --nolog ".split())


"""
1.在spider爬虫类中的yield可以发送多种类型数据
    item request dict none
    
2.在一个解析函数中可以存在多个yield关键字

3.如果需要在解析函数中构建一个新的请求对象需要用到Request
    scrapy.Request
    创建新的请求对象需要绑定一个新的解析函数（需要开发者自己手动创建）
        构建完成之后需要进行绑定：callback=你自己构建的解析函数引用
        如果自己构建的解析函数有形式参数则使用cb_kwargs去进行传递
"""