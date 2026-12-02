
# """
# csv比txt更常用，因为当一行文本中含有多个需要提取的信息
# csv可以更好的处理每一行信息的提取
# """

# # with open("students.csv",encoding="UTF-8") as file:
# #     for line in file:
# #         #先取出每一行的文本信息
# #         #然后用split函数进行分割，每个，会被看成分隔符，将其相邻部分分开
# #         #split函数会将分开之后的所有部分存入一个列表，用一个列表来接收分开后的信息
# #         row = line.rstrip().split(",")
# #         print(f"{row[0]} is in {row[1]}")

# #         #如果能准确知道每一行解包之后由几个变量，可以直接全部进行赋值,例如：
# #         name,house = line.rstrip().split(",")
# #         print(f"{name} is in {house}")



# # students = []

# # with open("students.csv",encoding="UTF-8") as file:
# #     for line in file:
# #         name,house = line.rstrip().split(",")
# #         #直接将提取到的信息存为字典
# #         student = {"name":name,"house":house}
# #         students.append(student)

# # def get_name(student):
# #     return student["name"]

# #key用来设置排序的依据，但是调用函数只能传递函数名，这样才能成功调用
# #sorted会自动传递参数名给get_name的
# # get_name      # 函数本身
# # get_name(x)   # 调用函数，得到函数的返回值
# # key 需要的是一个能够接收列表元素并返回排序依据的函数，
# # 因此写 key=get_name，而不是 key=get_name()
# #写函数表示将函数本身交给另一个函数用，
# #调用函数则是只能得到一个返回值
# # for student in sorted(students,key=get_name):
# #     print(f"{student['name']} is in {student['house']}")

# #lambda函数就是定义了一个函数，然后立马调用它，立马返回它，就可以使用lambda函数
# # for student in sorted(students,key=lambda student:student["name"]):
# #     print(f"{student['name']} is in {student['house']}")


# import csv

# students = []

# #直接用csv的reader函数来读取文件的每一行，csv会自动处理好，和引号里面
# #的逗号之类的边界情况，可以直接提取需要的信息
# #这里之所以可以确定只有两个参数，是因为用引号括起来的地方是被看作一个参数
# # with open("students.csv",encoding="UTF-8") as file:
# #     row = csv.reader(file)
# #     for name,home in row:#确定信息里面只有两个参数可以这样写
# #         students.append({"name":name,"home":home})


# # for student in sorted(students,key=lambda student:student["name"]):
# #     print(f"{student['name']} is in {student['home']}")

# #采用DictReader的方式，只需要再csv信息中的第一行加上每一列的列名
# #然后就可以按照列名来进行一系列操作，并且不管之后信息文本中
# #如何变化，不管是多了很多列，还是交换了列之间的位置等等
# #只要列名和每一列元素的对上号，程序就不会出问题
# with open("students.csv",encoding="UTF-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         #将name和home写清楚这种，不管信息里面由多少种键值对，
#         #都只会将name和home这两个键值对存入列表
#         # students.append({"name":row["name"],"home":row["home"]})
#         students.append(row)#直接写row，会把信息中每一行所有的键值对都存入列表


# for student in sorted(students,key=lambda student:student["name"]):
#     print(f"{student['name']} is in {student['home']}")
#     print(student)



"""
以下是如何写入csv
"""
import csv

name = input("what's your name? ")
home = input("where's your home? ")

#writerow()是一行一行写，表示的是写入一行的信息
#writer会自动帮我们进行分隔，例如我们写入的home里面有，之类的，writer
#会自动给我们加一个“”来表示这是一个信息，不会被分隔开
#在写入的时候需要注意使用英文的标点符号，这样才能进行正确的信息分隔
#比如地址里面用中文的‘，’就不会被视为一个信息，不会被双引号在文本中括起来

#由于编译器的转化问题，所以写入的时候可能出现很多空行的情况
#只需要在open函数中加入newline = ""就可以解决，这表示完全将换行交给csv处理
with open("students.csv","a",encoding="UTF-8",newline = "") as file:
    writer = csv.writer(file)
    writer.writerow([name,home])


"""
用DictWriter也可以写入，但需要在写的时候加入列表名的顺序(写在一个列表里面)，
这样就算以后改变列表顺序，只要键值能对应上，就不会出问题
"""
with open("stuents.csv","a",encoding="UTF-8",newline="") as file:
    #列表名的顺序必须和文件中的顺序一致
    writer = csv.DictWriter(file,fieldnames=["name","home"])
    #只要列表顺序和文件中的顺序一致，字典中的键值对的顺序就不重要
    writer.writerow({"home":home,"name":name})
