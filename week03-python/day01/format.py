import re

#养成习惯，在输入的时候就进行简单数据清理，将首尾不必要的空格给清除
name = input("what's your name? ").strip()

#（）用于分组，也可以来捕获数据
# （？：其余内容）表示只分组，不捕获数据
matches = re.search(r"^(.+), ?(.+)$",name)

if matches:
    #group(1)表示捕获的第一个分组，group（2）则是捕获的第二个分组
    name = matches.group(2)+" "+ matches.group(1)
print(name)

"""
':='是海象运算符，可以从右到左的进行赋值，并且对这个值进行bool值判断
在赋值的时候将=改为：=
"""
#下面表示将search函数赋值给matches，然后对matches进行bool值判断
# if matches := re.search(r"^(.+), ?(.+)$",name):
#     name = matches.group(2)+" "+ matches.group(1)
