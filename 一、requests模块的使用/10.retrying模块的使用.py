import requests
from retrying import retry

num=1

@retry(stop_max_attempt_number=3)
def _parse_url(url):
    global num
    print("第%d次尝试" % num)
    num+=1
    headers={}
    # 超时的时候会报错并重试
    response=requests.get(url,headers=headers,timeout=3)
    # 状态码不是200，也会报错并重试
    assert response.status_code==200    # 此语句是"断言"，如果assert后面的条件为True则呈现继续运行，否则抛出异常
    return response

def parse_url(url):
    # 进行异常捕获
    try:
        response=_parse_url(url)
    except Exception as e:
        print('产生异常:',e)
        response=None
    return response

if __name__=='__main__':
    url="https://chinasoftinc.com/owa"
    print("---开始---")
    res=parse_url(url=url)
    print("-----结束-----","响应内容为：",res)