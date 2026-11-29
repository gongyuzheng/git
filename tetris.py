import tkinter as tk

row = 20
column = 20
block_size = 30
width = row * block_size
height = column * block_size
'''
初始化界面的大小
'''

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


window = tk.Tk()#构建窗口对象

canvas = tk.Canvas(window,width=width,height=height)
canvas.pack()#放置画板
draw_background(canvas)#调用画背景方法

window.mainloop()
