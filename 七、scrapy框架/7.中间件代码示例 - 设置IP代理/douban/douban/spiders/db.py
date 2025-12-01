import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse


class DbSpider(scrapy.Spider):
    name = 'db'
    start_urls = ['http://movie.douban.com/top250']

    def start_requests(self):
        url = 'https://movie.douban.com/top250?start={}&filter='
        for page in range(10):
            yield scrapy.Request(url.format(page * 25))

    def parse(self, response: HtmlResponse, **kwargs):
        print('请求头信息', response.request.headers)


if __name__ == '__main__':
    cmdline.execute('scrapy crawl db --nolog'.split())
