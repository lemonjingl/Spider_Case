import time
import random
from DrissionPage import ChromiumPage

class Xiaohongshu():
    def __init__(self):
        self.page=ChromiumPage()
        self.url='https://www.xiaohongshu.com/explore'

    def get_info(self):
        self.page.listen.start('api/sns/web/v1/homefeed')
        self.page.get(self.url)
        input()
        while True:
            # 进行下滑操作
            js_code=f"document.documentElement.scrollTop = document.documentElement.scrollHeight * {1000}"
            self.page.run_js(js_code)
            # 由于不清楚小红书是下滑多少个像素才能拿到包，所以我们需要使用page.listen.wait()来获取数据
            data_list=self.page.listen.wait(count=5,timeout=3)
            print('数据状态:',data_list)
            if data_list:
                for data in data_list:
                    print(data.response.body)


if __name__ == '__main__':
    xhs=Xiaohongshu()
    xhs.get_info()




# https://edith.xiaohongshu.com/api/sns/web/v2/comment/page?note_id=68e62c5700000000050109b2&cursor=68eceb1e00000000330252bd&top_comment_id=&image_formats=jpg,webp,avif&xsec_token=AB5ASBM23lzWCBtcFxnjeUGTDhMq2ych877e512RP8Gn4%3D
# https://edith.xiaohongshu.com/api/sns/web/v2/comment/page?note_id=68ed5df60000000007023a59&cursor=&top_comment_id=&image_formats=jpg,webp,avif&xsec_token=ABbwoJVjssEsfZ8su1366j41GOH_aG6y7g-5W6vTD09c4%3D