import tkinter as tk

row = 20
column = 20
block_size = 30
width = row * block_size
height = column * block_size
'''
初始化界面的大小
'''
pattern_list = {
    "0": [(0,0), (1,0), (0,1), (1,1)],    # 2×2正方形
    "S": [(1,0), (2,0), (0,1), (1,1)],    # S形：上排右两格，下排左两格
    "T": [(1,0), (0,1), (1,1), (2,1)],    # T形：上排三格上，排中间下面一格
    "I": [(0,0), (0,1), (0,2), (0,3)],    # I形：竖直4格长条
    "L": [(0,0), (0,1), (0,2), (1,2)],    # L形：左竖3格，右下角加一格
    "J": [(1,0), (1,1), (1,2), (0,2)],    # J形：右竖3格，左下角加一格
    "Z": [(0,0), (1,0), (1,1), (2,1)],    # Z形：上排左两格，下排右两格
}

"""各个图形相较于设定原点的左上角的相对位置"""

def draw_block(canvas,c,r,color="white"):
    x0 = c*block_size
    y0 = r*block_size
    #每一个方块左上角坐标
    x1 = c*block_size + block_size
    y1 = r*block_size + block_size
    #每一个方块右下角坐标
    canvas.create_rectangle(x0,y0,x1,y1,fill = color,outline="black",width=2)
    '''
    给画板加上方块基础背景，绘制以黑色为背景，白色为方块的画板
    canvas:画板对象
    c:方块所在列
    r:方块所在行
    '''

def draw_background(canvas):
    for ri in range(row):
        for ci in range(column):
            draw_block(canvas,ci,ri)
'''
用循环画出基础界面的背景
'''
def draw_pattern(canvas,r,c,pattern_list,colorp = "purple"):
    """绘制图案
    r:图案所定原点所在的行
    c:图案所定原点所在的列
    pattern_list:图案各个方格相对所定原点所处的位置
    图案颜色统一定为紫色
    """
    for block in pattern_list:
        block_c,block_r = block
        ri = r+block_r
        ci = c+block_c
        #根据相对位置以及所定原点的坐标得到绝对位置，从而获得点位的绝对位置来渲染图案
        if 0<=r<row and 0<=c<column:
            #只有在范围内的图案才渲染
            draw_block(canvas,ci,ri,color = colorp)




window = tk.Tk()#构建窗口对象

canvas = tk.Canvas(window,width=width,height=height)
canvas.pack()#放置画板
draw_background(canvas)#调用画背景方法
draw_pattern(canvas, 3, 3, pattern_list['0'])
draw_pattern(canvas, 3, 8, pattern_list['S'])
draw_pattern(canvas, 3, 13, pattern_list['T'])
draw_pattern(canvas, 8, 3, pattern_list['I'])
draw_pattern(canvas, 8, 8, pattern_list['L'])
draw_pattern(canvas, 8, 13, pattern_list['J'])
draw_pattern(canvas, 5, 18, pattern_list['Z'])
window.mainloop()
