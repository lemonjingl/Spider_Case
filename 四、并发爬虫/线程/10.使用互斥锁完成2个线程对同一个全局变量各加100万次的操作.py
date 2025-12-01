import time
import threading

g_num=0

def work1(num):
    global g_num
    for i in range(num):
        mutex.acquire() # 上锁
        g_num+=1
        mutex.release() # 解锁
    print("----in work1, g_num is %d---"%g_num)

def work2(num):
    global g_num
    for i in range(num):
        mutex.acquire() # 上锁
        g_num+=1
        mutex.release() # 解锁
    print("----in work2, g_num is %d---" % g_num)

# 创建一个互斥锁
# 默认是未上锁的状态
mutex=threading.Lock()

# 创建2个线程，让他们各自对g_num加1000000次
t1=threading.Thread(target=work1,args=(1000000,))
t1.start()

t2=threading.Thread(target=work2,args=(1000000,))
t2.start()

# 等待计算完成
while len(threading.enumerate())!=1:
    time.sleep(1)

print("2个线程对同一个全局变量操作之后的最终结果是:%s"%g_num)

# 输出结果：
import time
import threading

g_num=0

def work1(num):
    global g_num
    for i in range(num):
        g_num+=1
    print("----in work1, g_num is %d---"%g_num)

def work2(num):
    global g_num
    for i in range(num):
        g_num+=1
    print("----in work2, g_num is %d---" % g_num)


t1=threading.Thread(target=work1,args=(1000000,))
t1.start()

t2=threading.Thread(target=work2,args=(1000000,))
t2.start()

while len(threading.enumerate())!=1:
    time.sleep(1)

print("2个线程对同一个全局变量操作之后的最终结果是:%s"%g_num)

# 输出结果：
# ----in work2, g_num is 1985977----
# ----in work1, g_num is 2000000----
#
# 2个线程对同一个全局变量操作之后的最终结果是:2000000