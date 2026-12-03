import tkinter as tk
import random
row = 20
column = 20
block_size = 30
width = row * block_size
height = column * block_size
'''
初始化界面的大小
'''
time_update = 500  # 时间刷新的间隔常量定义为五百毫秒，也就是方块变换时间为五百毫秒一次

pattern_list = {
    "0": [(0, 0), (1, 0), (0, 1), (1, 1)],  # 2×2正方形
    "S": [(1, 0), (2, 0), (0, 1), (1, 1)],  # S形：上排右两格，下排左两格
    "T": [(1, 0), (0, 1), (1, 1), (2, 1)],  # T形：上排三格上，排中间下面一格
    "I": [(0, 0), (0, 1), (0, 2), (0, 3)],  # I形：竖直4格长条
    "L": [(0, 0), (0, 1), (0, 2), (1, 2)],  # L形：左竖3格，右下角加一格
    "J": [(1, 0), (1, 1), (1, 2), (0, 2)],  # J形：右竖3格，左下角加一格
    "Z": [(0, 0), (1, 0), (1, 1), (2, 1)],  # Z形：上排左两格，下排右两格
}

"""
各个图形相较于设定原点的左上角的相对位置
结果外部用字典保存字母信息，字典内部用列表加元组保存每个字母的具体坐标
"""

pattern_list_color = {
    "0": "blue",
    "S": "yellow",
    "T": "red",
    "I": "green",
    "L": "orange",
    "J": "purple",
    "Z": "pink"
        
}
'''给每个图形定义不同的颜色，并用字典保存，让画板可以通过索引调用'''


def draw_block(canvas, c, r, color="white"):
    x0 = c * block_size
    y0 = r * block_size
    # 每一个方块左上角坐标
    x1 = c * block_size + block_size
    y1 = r * block_size + block_size
    # 每一个方块右下角坐标
    canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black", width=2)
    '''
    给画板加上方块基础背景，绘制以黑色为背景，白色为方块的画板
    canvas:画板对象
    c:方块所在列
    r:方块所在行
    '''


def draw_background(canvas):
    for ri in range(row):
        for ci in range(column):
            draw_block(canvas, ci, ri)


'''
用循环画出基础界面的背景
'''


def draw_pattern(canvas, r, c, pattern_list, color):
    """绘制图案
    r:图案所定原点所在的行
    c:图案所定原点所在的列
    pattern_list:图案各个方格相对所定原点所处的位置
    每个图案定义不同颜色
    """
    for block in pattern_list:
        block_c, block_r = block
        ri = r + block_r
        ci = c + block_c
        # 根据相对位置以及所定原点的坐标得到绝对位置，从而获得点位的绝对位置来渲染图案
        if 0 <= r < row and 0 <= c < column:
            # 只有在范围内的图案才渲染
            draw_block(canvas, ci, ri, color)


window = tk.Tk()  # 构建窗口对象

canvas = tk.Canvas(window, width=width, height=height)
canvas.pack()  # 放置画板
draw_background(canvas)  # 调用画背景方法


def draw_block_motion(canvas, block, direction=[0, 0]):
    '''
    canvas:画板对象
    block:俄罗斯方块对象
    direction:移动的方向默认为0,0也就是不移动
    '''
    shape = block['kind']  # 获取方块的类型
    c, r = block['cr']  # 获取方块的起始坐标
    coordinate = block['pattern_list']  # 获取方块的新坐标

    dc, dr = direction  # 把方向分别用dc,dr行移动量，列移动量接收
    new_c, new_r = dc + c, dr + r  # 计算出下一个时间状态的新坐标
    block['cr'] = [new_c, new_r]  # 将方块的起始更新成新的坐标
    draw_pattern(canvas, new_r, new_c, coordinate, pattern_list_color[shape])
    # 最后调用绘制图案的方法完成方块的更新


def generate_block():
    #随机生成新的俄罗斯方块
    kind=random.choice(["0", "S", "T", "I", "L", "J", "Z"])
    cr=[column//2,0]
    """
    kind:从可能的俄罗斯方块模型随机抽取
    cr:定义原点行和列
    """
    new_block = {
        "kind": kind,
        "pattern_list": pattern_list[kind],
        "cr":cr
    }
    """定义俄罗斯方块的三个属性：类型，俄罗斯方块模型小方块位置，原点坐标
    """
    return new_block


def refresh():
    canvas.delete("all")  # 先清空所有的内容
    draw_background(canvas)  # 重新绘制画板
    window.update()  # 重复执行对窗口的命令
    global current_block#定义全局变量current_block，判断是否生成新俄罗斯方块
    if current_block is None:
        new_block = generate_block()
        draw_block_motion(canvas, new_block)
        current_block = new_block
    else:
        draw_block_motion(canvas, current_block,[0,1])


    window.after(time_update, refresh) # 不断递归执行对窗口的定时刷新

current_block = None

refresh()  # 调用窗口刷新的的方法

window.mainloop()
