import cowsay
import sys
from saying import hello

"""
如果直接导入saying模块，那么后面调用saying模块中的函数必须要使用saying.hello
库名.函数名的形式，这样编译器才能正确找到函数，否则就直接导入具体的函数
"""
# import saying


if len(sys.argv) == 2:
    # cowsay.cow("this is " + sys.argv[1])
    # cowsay.pig("this is " + sys.argv[1])
    hello(sys.argv[1])
    # goodbye(sys.argv[1])