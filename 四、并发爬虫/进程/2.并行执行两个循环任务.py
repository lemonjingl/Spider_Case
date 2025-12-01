import time
from multiprocessing import Process

def proc():
    while True:
        print("当前任务被子进行运行...")
        time.sleep(1)


if __name__=='__main__':
    p = Process(target=proc)
    p.start()
    while True:
        print("当前任务被主进程运行...")
        time.sleep(1)