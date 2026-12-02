"""
在property和属性.setter这两个装饰器中，拿这个类举例，
这两个装饰器方法中的self.price一定要写成self._price,这样才能不会触发无限递归
因为真正的实例属性（也就是存储数值的属性）是self._price,因为price只能通过
getter函数来返回，此时property里面返回的是_price，设置price的时候会自动调用
setter函数来设置，也设置在了_price中，用price这个属性只是提供一个对外的属性接口
真正的数值存储都在实例变量_price中
每次写self.price的时候就是在调用property装饰器，写self.prce = 的时候
就是在调用price.setter装饰器，包括在进行初始化的时候的设置，都会自动调用这俩装饰器
另外，Property和属性.setter两个装饰器一加上，这两个函数就不是方法，而变成属性了
所以这两个函数的访问方式和属性一致，也不需要加（），就按照属性访问
"""
class Book:
    def __init__(self,name,author,price=0):
        self.name = name
        self.author = author
        self.price = price

    def information(self):
        print(f"{self.name}'s author is {self.author},and price is {self.price}")

    #切记用_来区分实例变量和对外接口属性
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self,price):
        if price < 0:
            raise ValueError("price can not be < 0!")
        self._price = price


def main():
    harry = Book("Harry Poter","JK Roling",200)
    west = Book("West To The Journey","WuChengEn",100)

    harry.information()
    west.information()
    west.price = 200
    west.information()
    print(f"harry:{harry.price}")
    print(f"west:{west.price}")

if __name__ =="__main__":
    main()