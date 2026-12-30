# 学生管理系统（Python + Tkinter）

一个用 Python 标准库 `tkinter` 写的图形界面学生信息管理程序，支持增删改查，数据保存在本地 `data.txt`。

## 功能

- 1 添加学生
- 2 删除学生
- 3 修改学生
- 4 查询学生
- 5 显示所有学生
- 6 退出系统

## 运行环境

- Python 3.x（`tkinter` 为标准库，无需 `pip install` 任何第三方包）

## 运行

```bash
python main.py
```

> 请保证 `main.py`、`windows.py`、`data.txt` 在同一目录下运行。

## 文件说明

| 文件 | 说明 |
| --- | --- |
| `main.py` | 主程序，负责菜单循环与业务逻辑、数据读写 |
| `windows.py` | 所有 Tkinter 窗口的创建与交互 |
| `data.txt` | 学生数据，每行格式：`姓名,年龄,成绩` |
| `.gitignore` | 忽略 `__pycache__/`、`.venv/`、`.idea/` 等不该进仓库的文件 |

## 数据格式

`data.txt` 每行一条记录：

```
张杰,100,100
高志,22,98
```

## 后续计划

- [ ] 增加异常输入校验
- [ ] 支持成绩排序与统计
- [ ] 用 JSON 替代 txt 存储
