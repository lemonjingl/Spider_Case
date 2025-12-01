import scrapy.http
from scrapy import signals
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from itemadapter import is_item, ItemAdapter


class TxworkSpiderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the spider middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_spider_input(self, response, spider):
        # Called for each response that goes through the spider
        # middleware and into the spider.

        # Should return None or raise an exception.
        return None

    def process_spider_output(self, response, result, spider):
        # Called with the results returned from the Spider, after
        # it has processed the response.

        # Must return an iterable of Request, or item objects.
        for i in result:
            yield i

    def process_spider_exception(self, response, exception, spider):
        # Called when a spider or process_spider_input() method
        # (from other spider middleware) raises an exception.

        # Should return either None or an iterable of Request or item objects.
        pass

    def process_start_requests(self, start_requests, spider):
        # Called with the start requests of the spider, and works
        # similarly to the process_spider_output() method, except
        # that it doesn’t have a response associated.

        # Must return only requests (not items).
        for r in start_requests:
            yield r

    def spider_opened(self, spider):
        spider.logger.info('Spider opened: %s' % spider.name)


class TxworkDownloaderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the downloader middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_request(self, request, spider):
        # Called for each request that goes through the downloader
        # middleware.

        # Must either:
        # - return None: continue processing this request
        # - or return a Response object
        # - or return a Request object
        # - or raise IgnoreRequest: process_exception() methods of
        #   installed downloader middleware will be called
        return None

    def process_response(self, request, response, spider):
        # Called with the response returned from the downloader.

        # Must either;
        # - return a Response object
        # - return a Request object
        # - or raise IgnoreRequest
        return response

    def process_exception(self, request, exception, spider):
        # Called when a download handler or a process_request()
        # (from other downloader middleware) raises an exception.

        # Must either:
        # - return None: continue processing this exception
        # - return a Response object: stops process_exception() chain
        # - return a Request object: stops process_exception() chain
        pass

    def spider_opened(self, spider):
        spider.logger.info('Spider opened: %s' % spider.name)


class SeleniumDownloaderMiddleware:
    def __init__(self):
        try:
            # 初始化浏览器驱动
            self.service = Service('D:/app/chromedriver-win64/chromedriver.exe')
            self.browser = webdriver.Chrome(service=self.service)
        except Exception as e:
            print(f"初始化浏览器驱动时出错: {e}")

    """检测爬虫状态的：如果爬虫开启则执行什么逻辑可以使用这个方法完成控制，当爬虫被开启后就需要调用selenium开启一个浏览器完成网站访问"""
    @classmethod
    def from_crawler(cls, crawler):
        s = cls()
        # 如果爬虫关闭则调用 spider_closed 方法
        crawler.signals.connect(s.spider_closed, signal=signals.spider_closed)
        return s

    def process_request(self, request, spider):
        if hasattr(self, 'browser'):
            self.browser.get(request.url)
            # 创建等待对象
            waite_obj = WebDriverWait(self.browser, 10)
            # 这一步不是为了完成页面数据解析而是为了等待你要解析的数据渲染出来
            waite_obj.until(EC.presence_of_element_located((By.CLASS_NAME, 'recruit-list')))
            # 获取页面信息
            body = self.browser.page_source
            return scrapy.http.HtmlResponse(url=request.url, body=body, request=request, encoding='utf-8')
        else:
            print("浏览器驱动未正确初始化，无法处理请求。")
            return None

    def spider_closed(self, spider):
        if hasattr(self, 'browser'):
            try:
                self.browser.quit()
            except Exception as e:
                print(f"关闭浏览器驱动时出错: {e}")
