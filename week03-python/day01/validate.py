"""
正则表达式
re库是正则表达式的库
re.serach(模式，字符串,标志位)，表示需要在字符串丽面找到该模式
标志位是re库中的常量
"""
#这样写太麻烦，需要单独检查很多部分，所以可以用正则表达式来写

# email = input("what's your email? ").strip()

# #split()函数直接根据输入的分隔符将字符串分成几个字符串
# username,domain = email.split("@")

# #字符串自带的endswith()方法用来检查domain字符串的结尾是不是.com
# if username and domain.endswith(".com"):
#     print("Valid")
# else:
#     print("InValid")


import re

email = input("what's your email? ").strip()

#r表示使用的是正则表达式模式，类似于f-string表达式的f
#想在r模式中，“.”只表示字面意思的.，就需要在前面加\转移字符
# if re.search(r"^[^@]+@[^@]+\.com$",email):
# if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.com$",email):
#\w表示可以匹配Unicode字符,数字,_
#re.IGNORECASE是一个常量，表示忽略search函数中接收的大小写
if re.search(r"^\w+@(\w+\.)?\w+\.com$",email,re.IGNORECASE):
    print("Valid")
else:
    print("InValid")