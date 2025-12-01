import requests
from pprint import pprint

# 请求地址：http://www.cninfo.com.cn/new/commonUrl?url=disclosure/list/notice

url='http://www.cninfo.com.cn/new/disclosure'

headers={'User-Agent':"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36"}

data={
"column":"szse_latest",
"pageNum":"1",
"pageSize":"30",
"sortName":" ",
"sortType":" ",
"clusterFlag":"true",
}

res=requests.post(url,headers=headers,data=data)

pprint(res.json())