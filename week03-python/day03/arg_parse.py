"""
argparse库也叫做参数解析器，可以自动处理所有命令行
参数，（argv[1]这些），这样就不用sys库了
"""
import argparse

#设置该库的一个对象，调用参数列表的构造器创建对象
parser = argparse.ArgumentParser(description="meow like a cat")
#将自己命令行参数中的自定义参数添加到库中
#设置help和description是为了在帮助文档（-h）的时候看懂参数的意思
#设置default是为了在忘记输入argv参数的时候不报错，
# 设置type可以在之后调用的时候不需要管数值类型，因为已经设置好只能是int
parser.add_argument("-n",default = 1,help="number of times to meow",type = int)
#默认情况下，parse_args()会自动读取sys.argv的内容，
#这样就不用自行导入sys库了
args = parser.parse_args()

#这样必须在运行文件的时候输入命令行参数-n，否则会报错
#可以在python命令后面输入--help/-h来查看当前文档的命令行参数意思
for _ in range(args.n):
    print("meow")
