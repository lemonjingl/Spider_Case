import json
import requests
from lxml import etree

class SaveInfo():
    def __init__(self):
        self.url='https://www.4399.com/flash/'
        self.headers={'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36'}

    def save(self):
        with open('data.json','w',encoding='utf-8') as f:
            res=requests.get(self.url,headers=self.headers)
            res.encoding='gbk'

            # 数据解析
            html=etree.HTML(res.text)
            data_list=html.xpath('//ul[@class="n-game cf"]/li/a')

            all_list=[]
            for i in data_list:
                item=dict()
                item['title'] = i.xpath('b/text()')[0]
                item['href']='https://www.4399.com'+i.xpath('@href')[0]
                all_list.append(item)
            # f.write(json.dumps(all_list))
            # # 禁止ascii编码
            f.write(json.dumps(all_list, indent=2, ensure_ascii=False))

s=SaveInfo()
s.save()

