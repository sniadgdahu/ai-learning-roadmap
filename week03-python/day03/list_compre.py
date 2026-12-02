"""
列表推导式，[在方括号里面写一系列逻辑推导，得到符合条件的列表]
"""

# students = [
#     {"name":"serena","house":"sichuan"},
#     {"name":"karry","house":"chongqin"},
#     {"name":"liam","house":"chongqin"},
#     {"name":"mjq","house":"henan"}
# ]

#列表推导式，先写需要的结果，遍历列表，需要满足的条件
# chongqin = [
#     student["name"] 
#     for student in students 
#     if student["house"] == "chongqin"
# ]
# #用解包解开列表输出数据
# print(*chongqin)


"""
filter(函数名，应用的列表)，filter函数需要传入的函数
是一个可以true/false的函数，然后传入需要进行判断的对象序列
只有满足条件的，才能被加入列表，最终得到的结果是一个列表
"""

# def is_chongqin(s):
#     return s["house"] == "chongqin"


# chongqins = filter(is_chongqin,students)

# # print(*chongqins)

# for i in chongqins:
#     print(i["name"])

"""
字典推导式，和列表推导式差不多，只不过用{}来描述
以下是给每个student设置好键值对，他们的值都是“chongqin”
"""
# students = ["karry","liam"]
# chongqnis = {student :"chongqin" for student in students}
# print(chongqnis)

"""
enumerate()函数，当使用enumerate()函数遍历序列时，不仅能获取该对象，
还能获取该对象的索引值，并返回两个结果，该对象的索引值和该对象
"""
students = ["karry","serena","liam","jackson"]

for i,student in enumerate(students):
    print(i+1,student)
