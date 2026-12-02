import student
import calculator
import utils.formatter


def main():
    student1 = student.get_student()
    average = calculator.score_average(student1)
    #设置变量名要避免和各种关键字以及文件已有的名字重合
    result = utils.formatter.out(student1,average)
    #直接打印数据，return只会返回，并不会在终端显示打印数据
    print(result)


if __name__ == "__main__":
    main()