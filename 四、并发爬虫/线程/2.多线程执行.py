import time
import threading

def saymiss():
    print('pxy,i miss you')
    time.sleep(1)

if __name__ == '__main__':
    start=time.time()
    for i in range(5):
        t=threading.Thread(target=saymiss)
        #启动线程，即让线程开始执行
        t.start()
    end=time.time()
    print(f'运行了{end-start}秒')

