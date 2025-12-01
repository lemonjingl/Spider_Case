import redis

with redis.Redis() as redis_client:
    redis_client.lpush('top250:start_urls','https://movie.douban.com/top250?start=0&filter=')
    print('插入完成...')
    redis_client.close()