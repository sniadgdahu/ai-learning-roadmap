
class Vault():
    #给参数设置默认值，使得参数列表可变，由默认值的参数可以不传值，但是
    #有默认值的参数的右边的所有参数都必须有默认值
    def __init__(self,dollars=0,rmbs=0,cashes=0):
        self.dollars = dollars
        self.rmbs = rmbs
        self.cashes = cashes


    def __str__(self):
        return f"{self.dollars} dollars, {self.rmbs} rmbs, {self.cashes} cashes"

    """
    运算符重载，重新定义加法的意义，定义可以相加的两个变量的类型，
    然后再方法里面写好如何进行加法运算，需要返回什么内容
    还可以重载其它符号，比如减法，>=,<=等等
    """
    def __add__(self, other):
        dollars = self.dollars +other.dollars
        rmbs = self.rmbs + other.rmbs
        cashes = self.cashes + other.cashes
        return Vault(dollars,rmbs,cashes)


serena = Vault(200,300,400)
print(serena)

karry = Vault(100,200)
print(karry)

total = serena + karry
print(total)
