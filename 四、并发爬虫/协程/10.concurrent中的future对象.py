import time
from concurrent.futures import  Future
from concurrent.futures.thread import ThreadPoolExecutor
from concurrent.futures.process import ProcessPoolExecutor

def func(value):
    time.sleep(1)
    print(value)
    return 14

# 创建线程池
pool=ThreadPoolExecutor(max_workers=2)

# 或创建进程池
# pool=ProcessPoolExecutor(max_workers=3)

for i in range(4):
    fut=pool.submit(func,i) # 返回的是一个Future对象，fut.result()才是返回结果
    print(fut)