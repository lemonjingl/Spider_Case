import time

def saymiss():
    print('pxy,i miss you')
    time.sleep(1)

if __name__ == '__main__':
    start=time.time()
    for i in range(5):
        saymiss()
    end=time.time()
    print(f'{end-start}秒"')