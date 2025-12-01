import csv

rows = [
    {
        "class_name": "21级Python",
        "name": '小王',
        "gender": '男',
        "phone": '13146060xx1',
        "qq": '123456xx1'
    },
    {
        "class_name": "23级Python",
        "name": '小李',
        "gender": '男',
        "phone": '13146060xx2',
        "qq": '123456xx2'
    },
    {
        "class_name": "25级Python",
        "name": '小赵',
        "gender": '女',
        "phone": '13146060xx3',
        "qq": '123456xx3'
    },
    {
        "class_name": "25级Python",
        "name": '小红',
        "gender": '女',
        "phone": '13146060xx4',
        "qq": '123456xx4'
    },
]

with open('test1.csv','w',newline='')as f:
    # 创建一个csv的DicWriter对象
    f_csv=csv.DictWriter(f,['class_name','name','gender','phone','qq'])
    # 写入一行（我们用第一行当做表头）
    f_csv.writeheader()
    # 写入多行
    f_csv.writerows(rows)
