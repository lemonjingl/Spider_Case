import requests

# 图片的url
url="https://q0.itc.cn/q_70/images03/20240705/22876c7f222e4f169a741a978543baae.jpeg"

# 响应本身就是一个图片,并且是二进制类型
res=requests.get(url=url)

# 以二进制写入的方式打开文件
with open('篮球.jpeg','wb') as f:
    f.write(res.content)