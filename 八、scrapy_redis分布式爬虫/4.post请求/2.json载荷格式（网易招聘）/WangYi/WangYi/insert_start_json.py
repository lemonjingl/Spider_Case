import json

import redis

def push_form(redis_client,data_dict):
    redis_client.lpush('wy_info:start_form',data_dict)

if __name__ == '__main__':
    with redis.Redis() as redis_client:
        for page in range(1,14):
            data = {
                "currentPage": page,
                "pageSize": 10,
                "keyword": "python"
            }
            data_dict={'json_data':data}
            # redis无法直接保存python的字典对象，需要将对象转为字符
            push_form(redis_client,json.dumps(data_dict))