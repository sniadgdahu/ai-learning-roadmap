"""
global 全局变量关键字，python中的全局变量是将变量定义在全局中，
但是其余的方法里面只能读取全局变量，不能修改全局变量，
哪个方法里面想要修改全局变量，就必须在该方法中声明全局变量， global 变量

如果一个方法中有和全局变量同名的局部变量，那么在这个函数中对此变量的操作都是
作用于局部变量上，对全局变量不会有任何作用
"""

balance = 0

def main():
    print("banlace:",balance)
    deposit(100)
    withdraw(50)
    print("balance:",balance)

def deposit(n):
    global balance #声明全局变量，声明之后才能对全局变量进行修改
    balance += n


def withdraw(n):
    global balance
    balance -= n

if __name__ == "__main__":
    main()