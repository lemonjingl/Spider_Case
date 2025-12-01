import csv

# with open('test.csv') as f:
#     # 创建一个reader对象，迭代时能够提取到每一行（包括表头）
#     f_csv = csv.reader(f)
#     for row in f_csv:
#         print(type(row), row)

# 读取 csv 文件内容并封装为字典
with open('test1.csv')as f:
    # 创建一个reader对象
    f_csv=csv.DictReader(f)
    for i in f_csv:
        print(i)