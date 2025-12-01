import time
from concurrent.futures import ThreadPoolExecutor,as_completed

def get_html(time_atrr):
    time.sleep(time_atrr)
    print(f'获取页面{time_atrr}成功')
    return time_atrr


# 创建线程池对象
executor=ThreadPoolExecutor(max_workers=2)

# 批量提交任务并获取已经执行成功的task的返回值i
time_attr_list=[3,2,5,4]
all_task=[executor.submit(get_html,time_attr) for time_attr in time_attr_list]

# 根据任务的传递顺序依次返回执行结果
# for future in all_task:
#     print(f'页数:{future.result()}')

# as_completed:线程任务只要执行完就能获取到返回值
for future in as_completed(all_task):
    data=future.result()
    print(f'页数：{data}')
