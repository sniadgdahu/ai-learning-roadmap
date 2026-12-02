
"""
继承直接在定义子类的时候，在括号里面直接写父类的名字就行，不需要extend关键字
super()函数表示调用父类，__init__(参数)，表示调用父类的初始化方法，
并且传入父类初始化方法需要的参数
"""

class Wizard():
    def __init__(self,name):
        if not name:
            raise ValueError("Missing name!")
        self.name = name

    def __str__(self):
        return f"{self.name}"


class Student(Wizard):
    def __init__(self, name,house):
        super().__init__(name)
        self.house = house

    def __str__(self):
        return f"\n{super().__str__()} is from {self.house}"


class Professor(Wizard):
    def __init__(self, name,subject):
        super().__init__(name)
        self.subject = subject

    def __str__(self):
        return f"\n{super().__str__()} is teaching {self.subject}"


def main():
    wizard = Wizard("albus")
    student  = Student("serena","sichuan")
    professor = Professor("karry","math")
    print(wizard,student,professor)


if __name__ == "__main__":
    main()