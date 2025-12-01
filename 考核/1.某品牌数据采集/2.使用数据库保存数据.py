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
        self.db=pymysql.connect(host='localhost',user='root',password='123456',db='py_spider')
        self.cursor=self.db.cursor()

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
            self.insert_data(title,create_date,open_method,cooperation_period,area_requirement)


    def create_table(self):
        sql="""create table if not exists winshang(
            title varchar(100),
            create_date varchar(100),
            open_method varchar(50),
            cooperation_period varchar(100),
            area_requirement varchar(100)
        )"""
        try:
            self.cursor.execute(sql)
            print('表创建成功')
        except Exception as e:
            print(f'表创建失败,{e}')

    def insert_data(self,*args):
        sql="""insert into winshang(title,create_date,open_method,cooperation_period,area_requirement) values (%s,%s,%s,%s,%s)"""
        try:
            self.cursor.execute(sql,args)
            self.db.commit()
            print('数据插入成功')
        except Exception as e:
            self.db.rollback()
            print('数据插入失败:',e)


    def main(self):
        self.create_table()
        self.get_detail_info()


if __name__ == '__main__':
    win=WinShang()
    win.main()
