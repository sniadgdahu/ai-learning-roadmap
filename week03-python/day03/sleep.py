"""
generator()生成器，可以把函数定义为生成器，它可以帮助我们生成大量的数据，
但是每次只返回给我们一小部分，这样可以保证内存和CPU不会因为大量数据而崩溃
生成器就是正常写函数，然后返回值的时候，用yield关键字，不用return
"""

def main():
    n = int(input("what's n? "))
    for i in sleep(n):
        print(i)

def sleep(n):
    for i in range(n):
        #yield这里返回的可以看作是一个迭代器，迭代器可以在循环中逐个遍历每个元素
        yield "mua~"*i

if __name__ == "__main__":
    main()