import tkinter as tk
import config

class Canvas:
    def __init__(self,master):
        self.canvas = tk.Canvas(master,width=config.width,height=config.height)
        self.canvas.pack()

    def draw_block(self,canvas, c, r, color="white"):
        x0 = c * config.block_size
        y0 = r * config.block_size
        # 每一个方块左上角坐标
        x1 = c * config.block_size + config.block_size
        y1 = r * config.block_size + config.block_size
        # 每一个方块右下角坐标
        self.canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="black", width=2)
        '''
        给画板加上方块基础背景，绘制以黑色为背景，白色为方块的画板
        canvas:画板对象
        c:方块所在列
        r:方块所在行
        '''
    def draw_background(self,canvas):
        for ri in range(config.row):
            for ci in range(config.column):
                self.draw_block(canvas, ci, ri)

    def draw_pattern(self,canvas, r, c, pattern_list, color):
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
            if 0 <= r < config.row and 0 <= c < config.column:
                # 只有在范围内的图案才渲染
                self.draw_block(canvas, ci, ri, color)

    def draw_block_motion(self,canvas, block, direction=[0, 0]):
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
        self.draw_pattern(canvas, new_r, new_c, coordinate, config.pattern_list_color[shape])
        # 最后调用绘制图案的方法完成方块的更新
        return block
    def is_valid_position(self, block, new_cr):
    # 判断方块移动到 new_cr 后，是否仍在棋盘范围内
        for block_c,block_r in block["pattern_list"]:
            new_c = block_c + new_cr[0] 
            new_r = block_r + new_cr[1]
            #原点移动后其他方块的新坐标
            if new_c >= config.column or new_c < 0 or new_r >= config.row or new_r < 0:
                return False
            #c,r坐标有越界，直接返回false
            
        return True#遍历完所有方块没问题后，返回true

    #12.13
    def is_xuan(self, column,new_list):
        # 判断方块旋转后，是否仍在棋盘范围内
            for block_c,block_r in new_list:
                new_c = block_c + column
                #原点移动后其他方块的新坐标
                if new_c >= config.column or new_c < 0:
                    return False
                #c,r坐标有越界，直接返回false
                
            return True#遍历完所有方块没问题后，返回true
    
