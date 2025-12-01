import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse

class TxWorkSpider(scrapy.Spider):
    name = 'tx_work'
    # allowed_domains = ['careers.tencent.com']
    # start_urls = ['http://careers.tencent.com/']

    def start_requests(self):
        for page in range(1,11):
            url=f'https://careers.tencent.com/search.html?index={page}'
            yield scrapy.Request(url)

    def parse(self, response:HtmlResponse,**kwargs):
        div_list=response.xpath('//div[@class="recruit-list"]')
        for div in div_list:
            item=dict()
            item['title']=div.xpath('.//span[@class="job-recruit-title"]/text()').extract_first()
            item['address']=div.xpath('.//span[@class="job-recruit-location"]/text()').extract_first().strip()
            item['experience']=div.xpath('./a/p[1]/span[5]/text()').extract_first()
            item['skill']=div.xpath('./a/p[1]/span[1]/text()').extract_first()
            item['recruit']=div.xpath('..//p[@class="recruit-text"]/text()').extract_first()
            yield item

if __name__ == '__main__':
    cmdline.execute('scrapy crawl tx_work --nolog'.split())