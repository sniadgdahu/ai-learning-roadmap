"""
从推特的url中获取用户名
"""

#假设推特URL：https://twitter.com/用户名

"""
下面这个方法漏洞太多，可以用正则表达式来匹配
"""
# url = input("URL:").strip()
# #replace(A,B)函数表示将字符串的A部分换成B
# username = url.replace("https://twitter.com/","")
# print(f"Username:{username}")

import re

# sub（）函数是正则字符串的替换函数
# re.sub(模式（我们找的内容的正则表达式），替换（用什么替换找到的内容），
#        在哪个字符串上进行替换操作，count=替换次数，flags=正则常量（标志位）)

url = input("URL: ").strip()
#^表示从这个匹配的内容开始，前面的内容都不要，这样可以避免用户输入的是一个句子
#eg：my url is https...，就算这样输入，也只会从http..开始匹配，前面的不会要
# username = re.sub(r"^(https?://)?(www\.)?twitter\.com/","",url)
# print(f"UserName:{username}")

#(?:)表示之分组，不捕获，所以下面可以用group(1)
if matches := re.search(r"^(?:https?://)?(?:www\.)?twitter\.com/(.+)$",url,re.IGNORECASE):
    print(f"UserName:{matches.group(1)}")