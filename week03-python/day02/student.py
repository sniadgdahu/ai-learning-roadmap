"""
OOP：面向对象编程
"""
#python中，__init__()方法只需要负责初始化对象
#__new__()方法负责创建对象，但是__new__()方法python编译器会自动调用
#所以我们一般不需要调用，我们只需要负责init方法就行，在初始化的时候，
# python编译器会自动创建对象并初始化
class Student():
    # ... #可以直接用三个.来占位
    #类的参数列表也是可选的，可以直接给house设置一个默认值，这样可以不用
    #传递参数house的值，eg：house = None
    def __init__(self,name,house):#有参的构造函数，参数列表第一个必须是self
        #raise关键字可用于主动抛出异常，就像是try-except的综合
        #直接抛出异常类型，然后在括号里面写出异常提示
        
        
        self.name = name
        self.house = house

    #在类外直接输出对象会得到该对象的地址，但是写了str方法就可以在
    #这个方法中定义对象在类外被输出时，输出的形式
    #这样当对象在类外被输出的时侯，就会自动调用str方法，按照str方法的内容进行输出
    #str方法只有self参数
    def __str__(self):
        return f"{self.name} from {self.house}"


    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,name):
        if not name:
            raise ValueError("Missing name!")
        self._name = name

    @property
    def house(self):
        return self._house

    @house.setter
    def house(self,house):
        if house not in ["sichuan","chongqin","beijing"]:
            raise ValueError("Invalid House!")
        self._house = house

"""
类里面设置属性，一般都用getter，setter函数，getter函数前面加上@property注解
这样python编译器就会默认是getter函数，getter函数只有self一个参数
setter函数就加上这个属性的名字.setter，这样python编译器就会知道是setter函数
属性的getter和setter函数的名字必须和属性一致，setter函数只有self和该属性两个参数
只要当代码里面出现self.属性 = ，或者对象.属性 = ，不管在什么位置出现，
编译器都会自动调用setter函数，所以对属性的限制，异常处理等等属性相关的操作
都可以直接在setter函数中写
另外，由于属性名和方法名不能重复，所以在getter和setter函数中出现的self.属性
的调用都要写成self._属性,并且只给在getter和setter函数中出现的属性的调用加上_
这两个方法外面的属性还是正常的写法
"""
    



def main():
    # name , house = get_student()  #按照顺序进行解包 
    # print(f"{name} from {house}")

    student = get_student()
    student.house = "beijing"
    print(f"{student.name} from {student.house}")
    #如果直接打印student，那就会得到student的地址，拿不到具体的数值
    print(student)
   
"""
列表是可变的，元组是不可变的，当元组里面有了列表，后续对列表进行修改，
然后再用元组对列表进行访问，可以访问到修改之后的列表元素
元组不允许替换自身某个位置上的元素。
如果这个位置上存放的是列表，列表内部仍然可以修改。
"""
     # for i in range(2):
    #     if student[2][i] == "高中":
    #         student[2][i] ="college"
    #     print(student[2][i])


    # print(f"{student[0]} from {student[1]}")

    


def get_student():
    """
    # name = input("Name: ")
    # house = input("House: ")
    # grade =[]
    # for _ in range(2):
    #     grade.append(input("Grade: "))

    #python中可以一次性返回多个值,实际上返回的是一个元组（name，house）
    #元组和列表差不多，也可以用下标进行访问，
    #只不过列表元素确定之后可以修改，但是元组中的元素确定之后就不能修改了。
    # return name,house  
#   return [name,house]  当返回多个值的时候，默认的是元组数据类型，但也可以写成
# 其它数据类型，只需要写成那种数据类型的形式就行，例如列表[],这样返回的就是列表
    # student = Student()
    # student.name = input("Name: ")
    # student.house = input("House: ")
    """

    name = input("Name: ")
    house = input("House: ")
    student = Student(name,house)#构造函数
    return student

if __name__ == "__main__":
    main()