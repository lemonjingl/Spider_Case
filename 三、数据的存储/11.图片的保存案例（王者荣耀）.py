import requests
import os
from urllib import parse,request

class WangZheInfo():
    def __init__(self):
        self.url='https://apps.game.qq.com/cgi-bin/ams/module/ishow/V1.0/query/workList_inc.cgi?'
        self.headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}
        # 定义保存图片的基础目录
        self.base_dir='王者荣耀游戏壁纸'
        if not os.path.exists(self.base_dir):
            os.makedirs(self.base_dir)

    def get_picture_info(self):
        for page in range(0,10):
            print(f'正在爬取第{page}页')
            params = {
                'activityId': '2735',
                'sVerifyCode': 'ABCD',
                'sDataType': 'JSON',
                'iListNum': '20',
                'totalpage': '0',
                'page': f'{page}',
                'iOrder': '0',
                'iSortNumClose': '1',
                'iAMSActivityId': '51991',
                '_everyRead': 'true',
                'iTypeId': '2',
                'iFlowId': '267733',
                'iActId': '2735',
                'iModuleId': '2735',
                '_': '1740930519215',
            }
            res=requests.get(url=self.url,headers=self.headers,params=params).json()
            yield res['List']

    def parse_picture_info(self,res):
        for picture_list in res:
            if picture_list:
                for picture_info in picture_list:
                    name=parse.unquote(picture_info['sProdName'])
                    print(name)
                    for i in range(2,9):
                        detail_url=parse.unquote(picture_info[f'sProdImgNo_{i}']).replace('200','0')
                        if detail_url:
                            self.save(detail_url,name,i)

    def save(self,url,name,index):
        try:
            # 创建以图片名称命名的子目录
            save_dir=os.path.join(self.base_dir,name)
            if not os.path.exists(save_dir):
                os.makedirs(save_dir)
            # 从URL中提取文件名
            file_name=url.split('/')[5]
            # 组合完整的保存路径
            save_path=os.path.join(save_dir,f'{index}_{file_name}')
            # 下载图片
            request.urlretrieve(url,save_path)
            print(f'{save_path}保存成功')
        except Exception as e:
            print(f'下载{url}失败，错误信息{e}')

    def main(self):
        res=self.get_picture_info()
        self.parse_picture_info(res)

if __name__=='__main__':
    w=WangZheInfo()
    w.main()


