"""
sys库是关于系统的库，引用了这个库我们可以在命令行后面输入程序需要的参数，
argv【下标】是命令行后的参数列表，下标从1开始，来存储我们程序中需要的参数
因为argv[0]存储的是当前运行程序或当前编译器解释的程序的名字
"""

import sys
# 传参数的时候用引号括起来的部分，会被视为一个参数
# if len(sys.argv) < 2:
#     print("Too few arguments")
# elif len(sys.argv) > 2:
#     print("Too many arguments")
# else:    
#     print("my name is:",sys.argv[1]) #此时argv[1]会获取命令行列表后的第一个参数

# 记得命令行输入完文件名字之后，空一格在输入需要的参数列表

# 可以用sys.exit来退出程序，下面这样写可以确保能正确执行到print语句
# 并且这样不会因为参数不够而抛出IndexError

# if len(sys.argv) < 2:
#     sys.exit("Too few arguments")
# elif len(sys.argv) > 2:
#     sys.exit("Too many arguments")
 
# print("my name is:",sys.argv[1])

# 列表获取切片[起始位置：结束位置：步长]
# 起始位置默认0，结束位置默认到最后，步长默认1，如果步长是-1，那就是逆向遍历

if len(sys.argv) < 2:
    sys.exit("Too few arguments")

for arg in sys.argv[1:]:#从索引1开始，因为索引0是程序的名字
    print("my name is:",arg)