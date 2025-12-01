import pymongo

# 0.连接到 MongoDB 服务器
client = pymongo.MongoClient("mongodb://localhost:27017/")

# 1.创建 SPIDER 数据库
db = client['SPIDER']

# 3.在 SPIDER 中创建集合
collection = db['spider_1']

# 5.插入一条示例数据
data1 = {
    "name": "example",
    "value": 42
}

data2 = {
    "name": "example1",
    "value": 43
}

insert_result = collection.insert_many([data1, data2])

# 2.查看有什么数据库
print("所有数据库:", client.list_database_names())

# 4.查看 SPIDER 中有什么集合
print("SPIDER 数据库中的集合:", db.list_collection_names())

# 6.查看 spider_1 中的数据
print("spider_1 集合中的数据:")
for i in collection.find():
    print(i)

# 7.删除一条数据
delete_result = collection.delete_one({'name': 'example'})
print(f"删除了 {delete_result.deleted_count} 条文档")

# 再次查看 spider_1 中的数据
print("删除数据后 spider_1 集合中的数据:")
for i in collection.find():
    print(i)

# 8.更新数据
# 假设我们要将 name 为 example1 的文档的 value 字段更新为 50
update_filter = {"name": "example1"}
update_data = {"$set": {"value": 50}}
update_result = collection.update_one(update_filter, update_data)

print(f"更新了 {update_result.modified_count} 条文档")

# 再次查看更新后 spider_1 中的数据
print("更新数据后 spider_1 集合中的数据:")
for i in collection.find():
    print(i)