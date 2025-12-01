from multiprocessing import Process

def work():
    print('子进程任务启动...')


if __name__ == "__main__":
    # 创建进程对象
    p = Process(target=work)
    # 启动进程
    p.start()