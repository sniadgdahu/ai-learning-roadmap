"""
import random表示的是导入整个random库，库中所有函数都会被导入
并且后面在程序中需要使用什么函数都需要用库名进行调用，
比如调用choice()函数需要写random.choice()
但是加上from关键字就可以具体调用库中需要的莫格函数，这样后续编程也不用使用
库名来调用函数，可以直接调用函数
例如调用random库中的choice()函数，就可以写：
from random import choice
coin = choice(["head","tail"])
但是这种写法需要确认你的程序中没有和choice名字一样的变量或函数，
如果有，就需要使用库名调用choice函数，以此来区分你现在用的是那个部分的
choice函数
"""

import random

from random import choice

coin2 = choice(["head","tail"])
print(coin2)
# 引用random库做一个抛硬币的小游戏
# random库的choice函数，接收一个列表，然后随机选出列表中的一个元素，
# 每个元素概率一样，这里的head是正面，tail是反面
coin = random.choice(["head","tail"])
# print(coin)


number = random.randint(1,10)#生成[1,10]之间的随机数

print(number)

card = ["1","2","3","4","5"]
random.shuffle(card)

for i in card:
    print(i)
