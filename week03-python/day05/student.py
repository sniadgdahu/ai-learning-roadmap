class Student:
    def __init__(self,name,chinese,math,english):
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english


def get_student():
    #input()函数只会获取一个字符串，输入的在多都会被当做一个字符串，不是一个列表
    #所以就只有一个元素，无法分配给四个变量，所以会报错
    #可以用split（）函数来用空格进行分割就可以得到四个变量了
    name,chinese,math,english = input("请输入这个学生的名字，并按语数英的顺序输入对应学科的成绩：").split()
    student = Student(name,int(chinese),int(math),int(english))
    return student