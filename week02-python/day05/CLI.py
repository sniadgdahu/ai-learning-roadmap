"""
CLI通讯录，也就是做一个命令行界面展示的通讯录
"""

import json

def main():
    while True:
        print("CLI通讯录")
        print("1.添加联系人\n"
              "2.删除联系人\n"
              "3.修改联系人\n"
              "4.搜索联系人\n"
              "5.保存JSON\n"
              "6.读取JSON\n"
              "7.查看所有联系人\n"
              "8.退出程序\n")
        try:
            n = int(input("请输入需要办理的业务（输入序号）："))
        except ValueError:
            print("请输入功能对应的数字序号")
        else:
            match n:
                case 1:
                    add_contacts()
                case 2:
                    delete_contacts()
                case 3:
                    update_contacts()
                case 4:
                    search_contacts()
                case 5:
                    save_json()
                case 6:
                    read_json()
                case 7:
                    show_all()
                case 8:
                    return
                case _:
                    print("请重新输入，没有该选项！")


contacts = []
names = []

def check_number(tel):
    while True:
        if len(tel) != 11 or not tel.isdigit():
            # print("电话号码有误，请重新输入")
            tel = input("电话号码有误，请重新输入 ")
            # return False
        else:
            # return True
            return tel


def check_name(name):
    while True:
        """
        not XX 表示对XX进行否定，如果XX是true，那么not XX就是false
        如果XX是false，那么not XX就是true，
        strip（）函数用于去除字符串首尾的空白元素，包括换行符，制表符这些
        空字符串strip()之后就只剩""，空字符串在判断条件中被视为false，
        不止空字符串，只要是空的任何一种数据类型，[],{}这些之类的都会
        在判断条件中被视为false
        """
        if not name.strip():
            name = input("名字不能为空，请重新输入姓名： ")
        # elif name in names:
        #     name = input("该名字已存在，请重新输入姓名： ")
        else:
            return name.strip()


def add_contacts():
    name =check_name(input("请输入联系人的姓名： ")) 
    
    if name in names:
        print("该联系人已在通讯录中！")
        return 
    else:
        tel = check_number(input("请输入联系人的电话： "))
        contacts.append({"name":name,
                        "tel":[tel]})
        names.append(name)
        print("联系人添加成功！")
        for contact in contacts:
            if name == contact["name"]:
                return show(contact)
        # return show_all()
        


def delete_contacts():
    name = check_name(input("请输入需要删除的联系人的姓名： "))
    if name in names:
        for contact in contacts:
            if name == contact["name"]:
                contacts.remove(contact)
                names.remove(name)
                show_all()
                return
    else:
        print("通讯录中没有该联系人！")
        return 
        

def update_contacts():
    name =check_name(input("请输入您需要修改的联系人的姓名： ")) 
    if name in names:
        try:
            n = int(input("请选择需要办理的业务：\n"
                        "1.修改旧号码\n"
                        "2.增加新号码\n"
                        "3.删除旧号码\n"
                        "4.修改联系人姓名\n"))
        except ValueError:
            print("请输入功能对应的数字序号")
        else:
            tels = []
            # p = {}
            for contact in contacts:
                if name == contact["name"]:
                    tels = contact["tel"]
                    # p = contact
            match n:
                case 1:
                    tel = check_number(input("请输入旧号码： "))
                    if tel in tels:
                        i = check_number(input("请输入新号码： "))
                        while True:
                            if i in tels:
                                print("该联系人已经拥有该号码，请重新输入新号码： ")
                                i = check_number(input("请输入新号码： "))
                            else:
                                tels[tels.index(tel)] = i
                                print("电话号码修改成功！")
                                return 
                    else:
                        print("该联系人没有此号码！")
                        return           
                case 2:
                    tel = check_number(input("请输入新号码： "))
                    if tel in tels:
                        print("该电话号码已存在！")
                        return
                    else:
                        tels.append(tel)
                        print("成功新增电话号码！")
                        return 
                case 3:
                    tel = check_number(input("请输入旧号码： "))
                    if tel in tels:
                        tels.remove(tel)
                        print("电话号码删除成功！")
                        return 
                    else:
                        print("该联系人没有此号码！")
                        return 
                case 4:
                    new_name = check_name(input("此联系人的新名字为： "))
                    while True:
                        if new_name in names:
                            new_name = check_name(input("该名字已使用，请重新输入： "))
                        elif new_name == name:
                            print("该名字与原名字相同，请重新输入！")
                        else:
                            break
                    for contact in contacts:
                        if name == contact["name"]:
                            contacts[contacts.index(contact)]["name"] = new_name
                            names[names.index(name)] = new_name
                            print("姓名修改成功！")
                            return 
                case _:
                    print("请重新输入，没有该选项！")
                    return 
    else:
        print("通讯录中没有此联系人！")
        return 


def search_contacts():
    name = check_name(input("请输入您要查找的联系人的姓名： "))
    if name in names:
        for contact in contacts:
            if name == contact["name"]:
                return show(contact)
    else:
        print("通讯录中没有此联系人！")
        return 

def show(contact):
    if contact in contacts:
        print(f"姓名： {contact['name']}\n"
              f"电话：{contact['tel']}")
    return


def show_all():
    if len(contacts) == 0:
        print("当前通讯录为空！")
    else:
        for contact in contacts:
            print(f"姓名： {contact['name']}\n"
                f"电话：{contact['tel']}")


def save_json():
    try:
        with open("CLI.json","w",encoding="UTF-8") as file:
            """
            dump(数据，存储到哪个文件)，ensure_ascii=false,表示不是ASCII编码
            也就是按照正常中文显示，indent=4，表示将文件中的JSON内容设置为
            按照4个空格进行缩进，方便阅读
            """
            json.dump(contacts,file,ensure_ascii=False, indent=4)

        print("JSON保存成功")
    except OSError:#OSError是文件路径或权限出现错误
        print("文件保存失败，请检查文件路径或权限！")



def read_json():
    try:
        with open("CLI.json","r",encoding="UTF-8") as file:
            data = json.load(file)#返回的数据需要被接收，在用于之后的数据处理
        # print("JSON读取成功")
    except FileNotFoundError:
        print("还没有保存过通讯录！")
        return

    except json.JSONDecodeError:
        print("JSON文件内容有误，无法读取！")
        return

    except OSError:
        print("文件读取失败，请检查文件路径或权限！")
        return 

    
    # 检查数据是否符合通讯录的基本结构
    #isinstance（对象，数据类型），用于判断该对象是不是此数据类型
    #all（许多条件），用于检查一组条件是否全部成立
    if not isinstance(data, list) or not all(
        isinstance(contact, dict)
        and "name" in contact #表示contact中必须存在'name'键
        and "tel" in contact
        for contact in data
    ):
        print("JSON文件中的通讯录数据结构不正确！")
        return

    # 恢复联系人列表
    contacts.clear()
    #extend()函数是将一个函数接在另一个函数的末尾，
    #注意extend（）函数直接修改原列表，不会创建一个新列表
    contacts.extend(data)

    # 同步姓名列表
    names.clear()
    for contact in contacts:
        names.append(contact["name"])

    for contact in contacts:
        print(contact)
    print("JSON读取成功")


if __name__ == "__main__":
    main()
    