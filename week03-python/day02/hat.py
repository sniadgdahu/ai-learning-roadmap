import random

class Hat:
    """
    在类中直接写变量名，表示这个变量是一个类变量，可以通过类名直接访问
    实例属性通常在 __init__() 中定义，
    但也可以在其他实例方法中通过 self.属性名 定义
    类属性：直接在类中定义，不需要 self.
    类方法需要在方法名字前面加上@classmethod装饰器，以此来表明该方法是一个类方法
    类方法的第一个参数由self改为cls
    类变量和类方法都是可以直接用类名进行访问的，不需要实例化对象才能访问
    """

    houses = ["sichuan","chongqin","shanghai","beijing"]

    @classmethod
    def sort(cls,name):
        print(name,"will go to",random.choice(cls.houses))

Hat.sort("serena")