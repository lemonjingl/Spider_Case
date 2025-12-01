import scrapy
from scrapy import cmdline
from scrapy.http import HtmlResponse

class BaiduSpider(scrapy.Spider):
    name = 'baidu'      # 爬虫名称
    allowed_domains = ['baidu.com']  # 运行访问的域名
    start_urls = ['http://baidu.com/']  # 爬虫入口

    """用于页面数据解析的"""
    # 因为parse函数是重写了spider类的parse函数，需要补齐参数（**kwargs）
    def parse(self, response:HtmlResponse,**kwargs):
        # 解析函数中存在response形参，接收的是响应对象，可以直接使用响应对象打印页面源代码
        print('响应对象信息：',response)
        print('页面文本数据：',response.text)
        print('响应对象状态码：',response.status)
        print('响应对象二进制数据：',response.body) # 如果数据是图片等二进制

        print('请求对象的url:',response.request.url)
        print('响应对象的url:',response.url)
        print('请求对象的方法:',response.request.method)
        print('请求头信息:',response.request.headers)
        print('响应头信息:',response.headers)


if __name__ == '__main__':
    cmdline.execute('scrapy crawl baidu --nolog'.split())

"""
创建scrapy项目分为两步：
    1.scrapy startproject <项目名称>
    2.cd <项目名称>
    3.scrapy genspider <爬虫文件> <站点路由>

运行scrapy项目：必须通过scarapy指令运行
    scrapy crawl <爬虫名称>
    
通过指令运行之后查看框架的执行日志发现执行有警告信息与报错信息(对依赖包降级）：
    pip install urllib3==1.26.18
    pip install Twisted==22.10.0
    pip install parsel==1.7.0
"""