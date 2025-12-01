import time
from concurrent.futures import ThreadPoolExecutor

def get_html(time_attr):
    time.sleep(time_attr)
    print(f'get page {time_attr} success')
    return time_attr

# 创建线程池对象
executor=ThreadPoolExecutor(max_workers=2)

# 批量提交任务并获取已经执行成功的task的返回值
time_attr_list=[3,2,4,5]

# 通过executor对象中的map获取已经完成的任务的返回值
for data in executor.map(get_html,time_attr_list):
    print(f'get page {data}') # 当前打印的返回值顺序与列表顺序一致
