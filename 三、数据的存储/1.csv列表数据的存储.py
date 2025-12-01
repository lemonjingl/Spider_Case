import csv

headers=['班级','姓名','性别','手机号','qq']
is_True=True

rows= [
    ["21级Python", '小王', '男', '13146060xx1', '123456xx1'],
    ["23级Python", '小李', '男', '13146060xx2', '123456xx2'],
    ["24级Python", '小赵', '女', '13146060xx3', '123456xx3'],
    ["25级Python", '小红', '女', '13146060xx4', '123456xx4'],
]

# newline=''：在 open 函数中添加这个参数，目的是让 csv 模块自己去处理换行符，避免与系统默认换行符产生冲突，从而消除多余的空行。
with open('test.csv','w',newline='')as f:
    # 创建一个writer对象，这样才能够写入csv格式数据到这个文件
    f_csv=csv.writer(f)
    # 写入一行（我们用第一行当做表头）
    f_csv.writerow(headers)
    # 写入多行（当作数据）
    f_csv.writerows(rows)
