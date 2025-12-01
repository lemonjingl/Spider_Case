# 某品牌数据采集
# 地址：http://www.winshangdata.com/brandList
# 需求：用scrapy框架采集本站数据，至少抓取5个分类，数据量要求2000以上
# 采集字段：标题、创建时间、开店方式、合作期限、面积要求
# 交付：(代码 + 思路 + 结果)截图上传该位置

import csv
import pprint
import time

import requests
import json
import os
import pymysql

class WinShang:
    def __init__(self):
        self.headers = {
            "Referer": "http://www.winshangdata.com/brandList",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36",
            "pwd": "mobile_regist",
            "token": "eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJ7XCJleHBpclwiOjE3NTM2Mjc5NTUzMzQsXCJ1aWRcIjpcIndzNDE2NjUzNDIzXCIsXCJ1dWlkXCI6XCIxMjM0NTZcIn0iLCJpYXQiOjE3NDg0NDM5NTV9.pSux975c0cXvu1i60Hq2YyZRXqqb-ND-f5y9biXR8oM",
            "uid": "ws416653423",
            "uuid": "123456"
        }
        self.url = "http://www.winshangdata.com/wsapi/brand/getBigdataList3_4"

    def get_brandId(self):
        brandId_list = []
        for _ in range(1,20):
            data = {
                "orderBy":"1",
                "pageNum":f'{_}',
                "pageSize":60,
            }
            data1 = json.dumps(data, separators=(',', ':'))
            response = requests.post(self.url, headers=self.headers,  data=data1, verify=False)
            print('状态码:',response.status_code)
            print(response.text)
            time.sleep(3)

            for i in response.json()['data']['list']:
                brandId_list.append(i['brandId'])
        return brandId_list

    def get_detail_info(self):
        brandId_list=self.get_brandId()
        url = "http://www.winshangdata.com/wsapi/brand/getBigdataBrandExpandDemand"
        for i in brandId_list:
            data = {
                "brandId": f"{i}"
            }
            data = json.dumps(data, separators=(',', ':'))
            time.sleep(3)
            respon = requests.post(url, headers=self.headers, data=data, verify=False)
            print("响应状态码:", respon.status_code)
            print("响应内容:", respon.text)
            res=respon.json()

            # 标题、创建时间、开店方式、合作期限、面积要求
            title=res['data']['brandName']
            create_date=res['data']['createDate']
            open_method=res['data']['kaiDianMode']
            cooperation_period=str(res['data']['qiXian_Min'])+'-'+str(res['data']['qiXian_Max'])+'年'
            area_requirement=str(res['data']['mianJi_Min'])+'-'+str(res['data']['mianJi_Max'])+'平方米'
            item=dict()
            item['title']=title
            item['create_date']=create_date
            item['open_method']=open_method
            item['cooperation_period']=cooperation_period
            item['area_requirement']=area_requirement
            self.save_data(item)

    def save_data(self,item):
        file_exists=os.path.exists('result.csv')
        with open('result.csv','a',newline='', encoding='gbk')as f:
            header=['title','create_date','open_method','cooperation_period','area_requirement']
            f_csv=csv.DictWriter(f,fieldnames=header)
            if not file_exists:
                f_csv.writeheader()
            f_csv.writerow(item)
            print(f'{item["title"]}保存成功')


if __name__ == '__main__':
    win=WinShang()
    win.get_detail_info()
