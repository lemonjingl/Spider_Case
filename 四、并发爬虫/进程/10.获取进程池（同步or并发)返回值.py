import time
from random import random
from multiprocessing import Pool


# 返回值从进程池获取，父子进程没有返回值
def proc_func(num):
    # 模拟随机延迟
    time.sleep(random())

    # 任务函数使用return将计算结果返回
    return num * num


if __name__ == '__main__':
    pool = Pool(5)

    # 存放future对象
    result_list = list()

    for item in range(1, 11):
        result = pool.apply_async(proc_func, args=(item,))

        # 将future对象添加到列表中
        result_list.append(result)

    for item in result_list:
        # 使用进程池结果对象中的get方法获取结果
        print(item.get())

if __name__ == '__main__':
    pool = Pool(5)
