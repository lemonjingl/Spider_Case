# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class DoubanItem(scrapy.Item):
    # define the fields for your item here like:
    # name = scrapy.Field()
    # 创建你要保存的字段，当前字段在保存之前会进行验证（会验证这个字段是否存在），这里的字段要和spider文件所创建的字段要一致
    title=scrapy.Field()
    score=scrapy.Field()
    review_number=scrapy.Field()
    img_url=scrapy.Field()

