import time
import threading

class MyThread(threading.Thread):
    def run(self):
        for i in range(3):
            time.sleep(1)
            msg="I'm"+self.name+'@ '+str(i)
            print(msg)

def test():
    for i in range(5):
        t=MyThread()
        t.start()

if __name__ == '__main__':
    test()

# 输出结果
# I'mThread-2@ 0
# I'mThread-3@ 0
# I'mThread-1@ 0
# I'mThread-5@ 0
# I'mThread-4@ 0
# I'mThread-4@ 1I'mThread-1@ 1I'mThread-3@ 1
#
#
# I'mThread-5@ 1
# I'mThread-2@ 1
# I'mThread-5@ 2
# I'mThread-2@ 2I'mThread-4@ 2
#
# I'mThread-1@ 2I'mThread-3@ 2