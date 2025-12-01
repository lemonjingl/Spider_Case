import redis

with redis.Redis() as redis_client:
    redis_client.lpush('dd_info:start_url','https://search.dangdang.com/?key=Python&act=input&page_index=1')
    print('插入成功')
    redis_client.close()