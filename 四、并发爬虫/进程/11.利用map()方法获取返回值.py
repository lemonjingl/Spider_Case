import time
from random import random
from multiprocessing import Pool

def proc_func(num):
    time.sleep(random())
    return num*num

if __name__ == '__main__':
    pool=Pool(5)
    result=pool.map(proc_func,range(1,11))
    print(result)