
def main():
    x = input("what's x? ")
    hello(x)

#被测试的函数必须要有返回值，也就是return，否则没有可以用来测试的数据
def hello(to = "world"):
    return f"hello,{to}"

if __name__ == "__mian__":
    main()