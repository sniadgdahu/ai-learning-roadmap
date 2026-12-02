"""
解包：可以在赋值的时候一次性赋值多个变量，这叫解包
在传参的时候，也可以直接传递列表等可以保留顺序的数据集合之类的，集合不能用
只不过需要在变量名前加*，这样python编译器会直接对
变量进行解包，解包后的值作为参数传递
"""
def total(dollar,cent,rmb):
    return (dollar * 17 + cent)*29 + rmb

# coins = [100,20,30]
#加了*表示对coins进行解包，解包后有三个参数，
# 分别传给参数列表的对应参数
# result = total(*coins)
# print(f"{result} rmbs")

#字典传入的不是三个值，而是三个键值对，所以字典解包用**
coins = {"dollar":100,"cent":20,"rmb":30}

print(f"{total(**coins)},rmbs")


#形参列表也可以接收可变参数*args，和可变关键字参数**kwargs
#可变参数就是普通数值，可变关键字参数就是有名字的参数，
# 就像字典，有键有值,但是是写成赋值的形式，而不是写成键值对的形式
def f(*args,**kwargs):
    print("args:",args)
    print("kwargs:",kwargs)


f(1,2,3,dollar=100,cent=20,rmb=30)