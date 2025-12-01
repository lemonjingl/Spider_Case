import os
import time
from multiprocessing import Process

nums=[11,22]

def work_1():
    print('子进程-1的pid为：%d,初始列表=%s'%(os.getpid(),nums))
    for i in range(1,4):
        nums.append(i)
        time.sleep(1)
        print('子进程-1的pid为：%d,操作后的列表=%s'%(os.getpid(),nums))

def work_2():
    print('子进程-2的pid为：%d,全局列表=%s'%(os.getpid(),nums))


if __name__ == '__main__':
    p1=Process(target=work_1)
    p1.start()
    p1.join()

    p2=Process(target=work_2)
    p2.start()
