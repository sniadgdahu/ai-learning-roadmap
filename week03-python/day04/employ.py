"""
封装主要解决的是：限制外部对对象内部数据的随意访问，
保护数据，并通过统一的方法控制数据修改。
"""

"""
子类情况	            调用结果
重写方法，不写 super()	只执行子类方法
重写方法，写 super()	父类方法和子类方法都可以执行
不重写方法	            直接继承并使用父类方法
"""

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def show_info(self):
        print(f"i'm {self.name},my salary is {self.salary}",end="")


class Developer(Employee):
    def __init__(self, name, salary,language):
        super().__init__(name, salary)
        self.language = language

    def show_info(self):
        #下面这样写会出现None，因为调用了父类函数的show_info()方法，
        #但是此方法没有返回值，直接写在print函数里面，首先会调用这个父类函数
        #然后得到这个函数的返回值，也就是None
        #所以在父类函数中返回字符串
        # print(super().show_info(),"my language is",self.language)
        print()
        super().show_info()
        print(",my language is",self.language)



class Manager(Employee):
    def __init__(self, name, salary,counts):
        super().__init__(name, salary)
        self.counts = counts

    def show_info(self):
        super().show_info()
        print(f",team has {self.counts} people")



class BankAccount:
    def __init__(self,name,account=0):
        self.name = name
        self.account = account

    #查询余额
    @property
    def account(self):
        return self._account



    @account.setter
    def account(self,account):
        if account < 0:
            raise ValueError("存款不能为负数")
        self._account = account

    def add_account(self,account):
        if account < 0:
            raise ValueError("存款不能为负数")
        self.account +=account

    def get_account(self,account):
        if account > self.account:
            raise ValueError("余额不足")
        elif account < 0:
            raise ValueError("取款不能为负")
        self.account -= account


def main():
    # serena = Employee("serena",30000)
    # serena.show_info()
    # karry = Developer("karry",100000,"Python")
    # karry.show_info()
    # liam = Manager("liam",50000,3)
    # liam.show_info()

    serena = BankAccount("serena",1000000)
    print(serena.account)
    serena.add_account(1000)
    print(serena.account)
    serena.get_account(500)
    print(serena.account)

if __name__ =="__main__":
    main()

