from tkinter import *


def open_window():
    win = Tk()
    win.title("学生管理系统")
    win.geometry("350x300+400+200")

    label = Label(win,text = "请用户输入数字1~6")
    #pack式布局方式，pady是上下留10像素间距
    label.pack(pady = 10)
    menu_text = ("1:添加学生\n"
                 "2:删除学生\n"
                 "3:修改学生\n"
                 "4:查询学生\n"
                 "5:显示所有学生\n"
                 "6:退出系统\n"
                    )

    #justify的意思是对齐
    Label(win,text = menu_text,justify = "left").pack(pady = 10)

    #Entry是输入框
    entry = Entry(win)
    entry.pack(pady = 5)

    result = Label(win,text = "")
    result.pack(pady = 10)
    user_input = ""

    def show_number():
        #entry.get()是获取输入（字符串）
        nonlocal user_input
        user_input = entry.get().strip()
        #config()是更改标签属性,text就是文本属性
        result.config(text = f"您输入的是:{user_input}")
        win.destroy()


    Button(win,text = "确定",command = show_number).pack()


    def close_x():
        nonlocal user_input
        user_input = "6"
        win.destroy()

    win.protocol("WM_DELETE_WINDOW",close_x)

    win.mainloop()
    return user_input


def open_window1():
    win = Tk()
    win.title("提示")
    win.geometry("350x300+400+200")

    Label(win,text = "输入有误，请输入数字1~6").pack(pady = 10)
    Button(win,text = "确定",command = win.destroy).pack(pady = 10)

    win.mainloop()


def open_add_win():
    win = Tk()
    win.title("添加学生")
    win.geometry("350x300+400+200")

    Label(win ,text = "姓名").pack(pady = 5)
    entry_name = Entry(win)
    entry_name.pack(pady = 5)

    Label(win,text = "年龄: ").pack(pady = 5)
    entry_age = Entry(win)
    entry_age.pack(pady = 5)


    Label(win,text = "成绩：").pack(pady = 5)
    entry_score = Entry(win)
    entry_score.pack(pady = 5)

    result = Label(win,text = "")
    result.pack(pady = 10)

    user_data = ["","",""]

    def confirm():
        user_data[0] = entry_name.get().strip()
        user_data[1] = entry_age.get().strip()
        user_data[2] = entry_score.get().strip()
        win.destroy()

        tip = Tk()
        tip.title("提示")
        tip.geometry("350x300+400+200")

        Label(tip,text = "添加学生信息成功").pack(pady = 10)
        Button(tip,text = "确定",command = tip.destroy).pack(pady = 10)
        tip.mainloop()

    Button(win, text="确定", command=confirm).pack(pady=10)

    win.mainloop()
    return user_data


def open_delete_win():
    win = Tk()
    win.title("删除学生功能")
    win.geometry("350x300+400+200")

    Label(win,text = "需要删除的学生的姓名").pack(pady = 10)
    entry_name = Entry(win)
    entry_name.pack(pady = 5)

    result = Label(win,text = "")
    result.pack(pady = 10)

    user_data = [""]

    def confirm():
        user_data[0] = entry_name.get().strip()
        win.destroy()


    Button(win,text = "确定" ,command = confirm).pack(pady = 10)
    win.mainloop()
    return user_data[0]


def open_delete_win1():
    win = Tk()
    win.title("删除学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "删除学生信息成功").pack(pady = 10)
    Button(win,text = "确定",command = win.destroy).pack(pady = 10)

    win.mainloop()


def open_delete_win2():
    win = Tk()
    win.title("删除学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "学生不存在").pack(pady = 10)
    Button(win,text = "确定",command = win.destroy).pack(pady = 10)
    win.mainloop()


def open_modify_win():
    win = Tk()
    win.title("修改学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "输入要修改的学生姓名").pack(pady = 10)
    entry_name = Entry(win)
    entry_name.pack(pady = 10)

    user_data = [""]

    def confirm():
        user_data[0] = entry_name.get().strip()
        win.destroy()


    Button(win,text = "确定",command = confirm).pack(pady = 10)
    win.mainloop()

    return user_data[0]


def open_modify_win1():
    win = Tk()
    win.title("修改学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "请输入修改后的名字").pack(pady = 10)
    entry_name = Entry(win)
    entry_name.pack(pady = 10)

    user_name = [""]


    def confirm():
        user_name[0] = entry_name.get().strip()
        win.destroy()

    Button(win,text = "确定",command = confirm).pack(pady = 10)
    win.mainloop()

    return user_name[0]

def open_modify_win6():
    tip = Tk()
    tip.title("提示")
    tip.geometry("350x300+400+200")

    Label(tip, text="修改学生信息成功").pack(pady=10)

    Button(tip, text="确定", command=tip.destroy).pack(pady=10)
    tip.mainloop()

def open_check_win():
    win = Tk()
    win.title("修改学生信息")
    win.geometry("350x300+400+200")

    user_choice = [""]
    Label(win,text = "更改后的姓名造成重名，是否直接交换姓名").pack(pady = 10)

    def choose_yes():
        user_choice[0] = "yes"
        win.destroy()

    def choose_no():
        user_choice[0] = "no"
        win.destroy()

    Button(win,text = "是",command = choose_yes).pack(pady = 10)
    Button(win,text = "否",command = choose_no).pack(pady = 10)

    win.mainloop()
    return user_choice[0]


def open_modify_win2():
    win = Tk()
    win.title("修改学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "是否继续yes/no").pack(pady = 10)
    entry_name = Entry(win)
    entry_name.pack(pady = 10)


    user_name = [""]

    def confirm():
        user_name[0] = entry_name.get().strip()
        win.destroy()
    
    Button(win,text = "确定",command = confirm).pack(pady = 10)
    win.mainloop()

    return user_name[0]


def open_modify_win3():
    win = Tk()
    win.title("修改学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "输入修改后的年龄").pack(pady = 10)
    entry_age = Entry(win)
    entry_age.pack(pady = 10)

    Label(win,text = "输入修改后的成绩").pack(pady = 10)
    entry_score = Entry(win)
    entry_score.pack(pady = 10)

    user_data = ["",""]


    def confirm():
        user_data[0] = entry_age.get().strip()
        user_data[1] = entry_score.get().strip()
        win.destroy()

        tip = Tk()
        tip.title("提示")
        tip.geometry("350x300+400+200")

        Label(tip,text = "修改学生信息成功").pack(pady = 10)

        Button(tip,text = "确定",command = tip.destroy).pack(pady = 10)
        
    Button(win,text = "确定",command = confirm).pack(pady = 10)

    win.mainloop()
    return user_data


def open_modify_win4():
    win = Tk()
    win.title("修改学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "输入有误").pack(pady = 10)

    def confirm():
        win.destroy()

    Button(win,text = "确定",command = confirm).pack(pady = 10)
    win.mainloop()


def open_modify_win5():
    win = Tk()
    win.title("修改学生信息")
    win.geometry("350x300+400+200")

    Label(win,text = "输入的学生不存在").pack(pady = 10)

    def confirm():
        win.destroy()

    Button(win,text = "确定",command = confirm).pack(pady = 10)

    win.mainloop()

def open_search_win():
    win = Tk()
    win.title("查询学生")
    win.geometry("350x300+400+200")

    Label(win,text = "输入要查询的学生的名字").pack(pady = 10)

    entry = Entry(win)
    entry.pack(pady = 10)

    user_name = [""]
    def confirm():
        user_name[0] = entry.get().strip()
        win.destroy()

    Button(win,text = "确定",command = confirm).pack(pady = 10)

    win.mainloop()
    return user_name[0]

def open_search_win1(name,age,score):
    win = Tk()
    win.title("查询学生")
    win.geometry("350x300+400+200")

    Label(win,text = f"姓名 : {name}").pack(pady = 10)
    Label(win,text = f"年龄 : {age}").pack(pady = 10)
    Label(win,text = f"成绩 : {score}").pack(pady = 10)

    Button(win,text = "确定",command = win.destroy).pack(pady = 10)

    win.mainloop()

def open_search_win2():
    win = Tk()
    win.title("查询学生")
    win.geometry("350x300+400+200")

    Label(win,text = "该学生不存在").pack(pady = 10)
    Button(win,text = "确定",command = win.destroy).pack(pady = 10)

def open_show_win(student_list):
    win = Tk()
    win.title("所有学生信息")
    win.geometry("350x300+400+200")

    #将所有学生拼成一段文字
    text = ""
    for student in student_list:
        text += f"姓名:{student['name']} 年龄:{student['age']} 成绩:{student['score']}\n"
    
    if not text:
        text = "当前没有任何学生信息"

    Label(win,text = text,justify = "left").pack(pady = 10)
    Button(win,text = "确定",command = win.destroy).pack(pady = 10)

    win.mainloop()

def open_exit_win():
    win = Tk()
    win.title("交互系统")
    win.geometry("350x300+400+200")
    
    Label(win,text = "退出系统成功").pack(pady = 10)
    Button(win,text = "确定",command = win.destroy).pack(pady = 10)

    win.mainloop()