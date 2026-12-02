"""
文件I/O的书写
"""

# name = input("what's your name? ")
"""
创建并打开文件，如果没有names.txt这个文件，程序会自动创建一个
w表示这是写入模式，需要向文件里面写入东西
但是w模式它每次写入的时候都会清空当前文件的内容，然后再进行写入
这样文件中的内容只有每次最后一个写入语句的内容，前面的内容都被清空
"""
# file = open("names.txt","w")

# file.write(name)

"""
现在可以用rm names.txt删除当前name的txt文档
然后用a模式来写入，a模式表示追加，它会把每次写入的内容直接接在上个
内容的后面，并且没有任何格式，就像：karryserena这样
想要有好看的输出，就可以将write里面的内容用f-string来书写成对应的格式
"""
# file = open("names.txt","a")

# file.write(f"{name}\n")
#file.close()
"""
可以用with关键字来打开并自动关闭文件，以免我们忘记了close函数从而没有关闭文件
with语法：
with open(文件名，模式) as 变量名：
变量名就是open函数返回的变量，用于后续访问文件
"""
# with open("names.txt","a") as file:
#     file.write(f"{name}\n")



"""
r是只读模式，可以读取文件中的内容，readlines（）表示读取文件中的所有行
open函数默认的是r模式
"""
with open("names.txt","r") as file:
    lines = file.readlines()#这时候将所有行都存入lines了

for line in lines:
    #使用rstrip函数是为了删掉字符串右边的空白，这样可以将字符串的输出
    #完全交与print函数，就不会受文件中的格式的影响
    print(f"hello,{line.rstrip()}")

#可以一边读取行一边打印，因为都是读取的文件中的所有行
# with open("names.txt","r") as file:
#     for line in file:
#         print(f"hello,{line.rstrip()}")


"""
如果想要对列表进行排序之后在输出，需要将列表加载到内存上，这样才能
对列表进行排序，并且加载到内存的只能由名字，不能有其他的东西，比如空格
换行符之类的，这些东西会影响sort函数的排序
"""
names = []
with open("names.txt") as file:
    for line in file:
        #用rstrip函数处理文件内容，使其只含有名字，没有其它
        names.append(line.rstrip())#这步是将名字加载到内存中，也就是列表里

for name in sorted(names):#对列表进行排序
    print(name)

#但是也可以先对文件进行排序，然后在输出
# with open("names.txt") as file:
#     for line in sorted(file):
#         print(line.rstrip())
