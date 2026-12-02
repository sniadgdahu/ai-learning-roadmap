"""
map(函数名，用到的参数)，函数是将一个函数的功能
应用到一系列的变量身上，括号里面的函数名就是需要调用的功能函数的名字
map函数得到的结果是一个list
"""


def main():
    yell("this"," is"," serena")

#这里的*是传入一个可变参数
def yell(*words):
    #将words的所有内容编程大写
    uppercased = map(str.upper,words)
    #这里的*是对列表进行解包，因为map函数的返回结果是一个列表
    print(*uppercased)


if __name__ == "__main__":
    main()