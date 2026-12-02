"""
try:
    可能会抛出错误的代码块，不会抛出错误的不用写，try块尽量简洁
except 错误类型：（错误类型比如：ValueError,NameError···）
    出现该错误类型的报错的时候，我们需要干什么，对用户进行文字提示，或者采取其他手段
else:
    没有抛出错误，没有执行except模块的语句，就可以执行else模块的语句，
    意思是只要try模块执行成功，就跳过except模块，执行else模块


pass关键字，不做任何处理，直接略过

raise可以用来主动抛出异常
"""

try:
    x = int(input("What's x? "))
except ValueError:
    # print("输入的x应该是一个整数")
    pass #直接略过，不做任何处理，，但是except仍然会捕捉异常，
    # 只不过进入异常之后，出现的是pass语句，pass语句就是不做任何处理
else:
    print(f"x is {x}" )  #这个样子执行print语句就不会报错Name Error
    
    
