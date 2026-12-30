#test commit

import windows

class_Info = []

def load_data():
    f = open("data.txt",'r',encoding="utf-8")
    global class_Info
    while True:
        line = f.readline()
        if not line:
            break
        line = line.strip()
        if not line:
            continue
        name,age,score = line.split(",")
        class_Info.append({"name":name,"age":age,"score":score})

    f.close()

def update_file():
    f = open("data.txt",'w',encoding="utf-8")

    global class_Info
    for Info in class_Info:
        line = f"{Info['name']},{Info['age']},{Info['score']}\n"
        f.write(line)

    f.close()

def print_menu():
    print("----------------")
    print("学生管理系统 V1.0")
    print("1:添加学生")
    print("2:删除学生")
    print("3:修改学生")
    print("4:查询学生")
    print("5:显示所有学生")
    print("6:退出系统")

def add_student():
    print("欢迎使用添加学生功能")
    #global关键字的含义是啥？表明在该函数所使用的变量是全局变量class_Info，而不是一个全新的而局部变量
    global class_Info

    # name = input("输入学生姓名：")
    # age = input("输入学生年龄：")
    # score = input("输入学生分数：")

    data = windows.open_add_win()
    name,age,score = data

    for info in class_Info:
        if info["name"] == name:
            print("学生姓名重复")
            return

    student = {
        "name" : name,
        "age" : age,
        "score" : score,
    }

    class_Info.append(student)
    update_file()
    #print("添加学生成功")

def delete_student():
    #print("欢迎使用学生的删除功能")
    global class_Info
    #name = input("需要删除的学生姓名：")
    name = windows.open_delete_win()
    for Info in class_Info:
        if Info["name"] == name:
            class_Info.remove(Info)
            update_file()
            #print("删除学生信息成功")
            windows.open_delete_win1()
            return
    #print("您输入的学生不存在")
    windows.open_delete_win2()

#修改函数有BUG，可以改成已存在的学生
def modify_student():
    global class_Info
    #name = input("请输入您要修改的学生的姓名:")
    name = windows.open_modify_win()

    #new_name = windows.open_modify_win1()

    #info在这里是浅拷贝？
    for info in class_Info:
        if info["name"] == name:
            #info["name"] = input("请输入修改后的学生姓名:")
            #info["name"] = windows.open_modify_win1()
            #update_file()

            new_name = windows.open_modify_win1()

            is_duplicate = False
            info1 = None
            for info1 in class_Info:
                if info1["name"] == new_name and name != new_name:
                    is_duplicate = True
                else:
                    is_duplicate = False

            if is_duplicate :
                choice = windows.open_check_win()
                if choice == 'yes':
                    temp = info["name"]
                    info["name"] = info1["name"]
                    info1["name"] = temp
                    update_file()
                    windows.open_modify_win6()
                else:
                    break
            else:
                info["name"] = new_name
                update_file()

            #print("修改姓名成功")
            #continuity = input("是否继续 yes/no:")
            continuity = windows.open_modify_win2()
            if continuity == "yes":
                #
                #
                info["age"],info["score"] = windows.open_modify_win3()
                update_file()
                #print("修改学生信息成功")
                return
            elif continuity == "no":
                return
            else:
                #print("输入有误")
                windows.open_modify_win4()
                return
    windows.open_modify_win5()

def search_student():
    global class_Info
    #name = input("请输入要查找的学生姓名:")
    name = windows.open_search_win()
    for info in class_Info:
        if info["name"] == name:
            #print(f'姓名：{info["name"]}, 年龄：{info["age"]}, 成绩：{info["score"]}')
            windows.open_search_win1(info["name"], info["age"], info["score"])
            return
    #print("所查询的学生不存在")
    windows.open_search_win2()

def show_student():
    #print("姓名————年龄————成绩")
    #这里的class_Info为啥不用global来声明变量为全局变量?这里只是读取而不是写或删
    #for student in class_Info:
        #print(student["name"], student["age"], student["score"])
    windows.open_show_win(class_Info)

def main():
    """实现主要业务逻辑"""

    load_data()

    #print_menu()
    while True:
        #print("---------------------------")
        choose = windows.open_window()

        #两种输入错误，显示处理后面再说
        if not choose.isdigit():
            windows.open_window1()
            continue
        choose = int(choose)
        if choose> 6 or choose < 1:
            windows.open_window1()
            continue

        if choose == 1:
            add_student()
        elif choose == 2:
            delete_student()
        elif choose == 3:
            modify_student()
        elif choose == 4:
            search_student()
        elif choose == 5:
            show_student()
        elif choose == 6:
            #print("退出系统成功")
            windows.open_exit_win()
            break

if __name__ == '__main__':
    main()