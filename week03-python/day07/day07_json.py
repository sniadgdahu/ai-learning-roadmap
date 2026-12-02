import json


"""
json的格式是用{}来存储一个json对象的内容，里面是通过字典的方式进行存储
当有多个json对象的时候就需要写成列表的形式，列表中的元素是字典，每个字典就是一个json对象
"""
# json_data = '{"name":"serena","age":20,"score":100},{"name":"karry","age":24,"score":90}'
# data = json.loads(json_data)

#''单引号只能放在一行，想要多行就可以用三引号
json_data = """[
    {"姓名":"serena","年龄":20,"分数":100},
    {"姓名":"karry","年龄":24,"分数":90}
    ]"""

# data = json.loads(json_data)

# print(type(json_data))
# print(type(data))
# print(type(data[0]))
# print(data)

# for data1 in data:
#     print(f'student:{data1["name"]}, score:{data1["score"]}')

# with open("students.json","w",encoding="UTF-8") as file:
#     #在dump函数里面设置不要ascii编码，这样可以保留中文，设置间距为4可以更好的排版
#     json.dump(data,file,indent = 4,ensure_ascii=False)

with open("students.json","r",encoding="UTF-8") as file:
    data = json.load(file)

# total = 0
# for student in data:
#      total += student["分数"]

# print(f"average:{total/len(data)}")

for student in data:
    if student["姓名"] == "serena":
        student["分数"] = 95

with open("students.json","w",encoding="UTF-8") as file:
    json.dump(data,file,ensure_ascii=False,indent=4)

with open("students.json","r",encoding="UTF-8") as file:
    data1 = json.load(file)

print(data1)
