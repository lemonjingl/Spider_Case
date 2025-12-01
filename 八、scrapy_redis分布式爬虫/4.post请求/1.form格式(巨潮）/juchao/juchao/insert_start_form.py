import json

import redis

def push_start_form(redis_client,form_data):
    redis_client.lpush('juchao_info:start_form',form_data)

if __name__ == '__main__':
    with redis.Redis() as redis_client:
        for page in range(1,14):
            form_data = {
                "column": "szse_latest",
                "pageNum": f"{page}",
                "pageSize": "30",
                "sortName": "",
                "sortType": "",
                "clusterFlag": "true"
            }
            form_data_dict={'form_data':form_data}

            # redis无法直接保存python的字典对象，需要将对象转为字符
            push_start_form(redis_client,json.dumps(form_data_dict))


"""
1.需要自己去构建请求对象，构建请求对象的方法是make_request_form_data而不是start_requests
2.在redis中保存的不再是url信息了，而且api需要携带的参数信息
"""