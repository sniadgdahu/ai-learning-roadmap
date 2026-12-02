# """
# 专门写一个文件用于测试calculator文件中的特定功能，这在进行单元测试
# 单元测试就是测试程序中的各个独立单元（也就是函数）
# """
# from calculator import squared

# def main():
#     test_squared()

# """
# 可以使用断言assert，直接生命某件事是真的，如果断言成立，不会发生任何事情
# 如果断言失败，会报错AssertionError，这时候可以使用try-except语句进行异常处理
# """

# def test_squared():
#     # if squared(2) != 4:
#     #     print("2 squared is not 4")

#     # if squared(3) != 9:
#     #     print("3 squared is not 9")

#     """
#     可以使用pytest工具来进行测试，这样可以不用编写一个一个的代码，
#     来分别取值类测试squared功能
#     """
#     try:
#         assert squared(2) == 4
#     except AssertionError:
#         print("2 squared is not 4")

#     try:
#         assert squared(3) == 9
#     except AssertionError:
#         print("3 squared is not 9")

# if __name__ == "__main__":
#     main()



"""
下面是使用pytest来进行单元测试，用pytest进行测试在用命令行运行文件的时候，
直接用pytest 文件名，而不是python 文件名，用pytest就可以直接调用pytest了
"""

from calculator import squared

import pytest

# 用pytest就可以直接只写断言语句，不用try-except，也不用主函数

# def test_squared():
#     assert squared(2) == 4
#     assert squared(3) == 9
#     assert squared(-2) == 4
#     assert squared(-3) == 9
#     assert squared(0) == 0

"""
我们可以对测试进行分类，每个部分选取几个代表值进行测试，
pytest会自动运行每个函数，各个函数之间的运行结果互不影响
比如第一个函数与逆行失败，依旧会运行第二个函数
"""

def test_positive():
    assert squared(2) == 4
    assert squared(3) == 9


def test_negative():
    assert squared(-2) == 4
    assert squared(-3) == 9


def test_zero():
    assert squared(0) == 0

"""
在pytest中，raises关键字用于检查某段代码是否抛出了指定异常，
所以要先导入pytest库，才能使用raises关键字
"""
#这个测试的是，当squared函数接收的参数是字符串
def test_str():
    with pytest.raises(TypeError):#表示我预期以下代码会抛出typeError异常
        #以下代码真的抛出了Type Error异常，与预期一致，因此，测试通过
        squared("cat")