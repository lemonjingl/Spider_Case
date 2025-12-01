import requests
from tqdm import tqdm

def download_video(url,save_path):
    res=requests.get(url=url,stream=True)

    # 获取视频资源大小
    total_video=int(res.headers.get('content-length',0))

    # 初始化下载大小
    download_size=0

    # unit:下载单位（字节）
    # unit_scale:自动调整单位
    # unit_divisor:单位换算（除数为1024）
    with open(save_path,'wb')as f,tqdm(total=total_video,unit='B',unit_scale=True,unit_divisor=1024)as bar:
        for chunk in res.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)
                download_size+=len(chunk)
                bar.update(len(chunk))

    print('下载完成......')


# 调用下载函数
url='http://sns-bak-v2.xhscdn.com/stream/79/110/84/01e7bc015c4b355f4f0370019536666b8b_84.mp4'
save_path='./骑车.mp4'
download_video(url,save_path)


