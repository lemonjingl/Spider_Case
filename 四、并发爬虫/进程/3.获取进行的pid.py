import os
from multiprocessing import Process

def proc():
    print(f'子进程运行中，pid={os.getpid()}')
    print('子进行即将退出...')

if __name__ == '__main__':
    print(f'父进程pid:{os.getpid()}')
    p=Process(target=proc)
    p.start()