import tkinter as tk
import config
import board
import block

class Tetris:
    def __init__(self):
        self.window =tk.Tk()
        self.canvas = board.Canvas(self.window)
        self.current_block = None  #将下落的方块初始化为空
        self.window.bind("<Left>", self.move_left)
        self.window.bind("<Right>", self.move_right)
        self.window.bind("<Down>",self.move_down)

        #12.10
        self.window.bind("<Up>",self.xuan_z)


    def refresh(self):
        self.canvas.canvas.delete("all")  # 先清空所有的内容
        self.canvas.draw_background(self.canvas.canvas)  # 重新绘制画板
        
        
        if self.current_block is None:
            block_obj = block.Block({})
            self.current_block = block_obj.generate_block()
            self.canvas.draw_block_motion(self.canvas, self.current_block,[0,0])
            
            
        else:
            if self.canvas.is_valid_position(self.current_block,self.current_block['cr']):
                self.current_block = self.canvas.draw_block_motion(self.canvas.canvas, self.current_block,[0,1])
            else:
                self.current_block=None
        self.window.update() 
        self.window.after(config.time_update, self.refresh) # 不断递归执行对窗口的定时刷新
    def move_left(self,event):
        if self.current_block is not None:
            c, r = self.current_block['cr']
            new_cr = [c - 1, r]
            #先得到预计坐标
            if self.canvas.is_valid_position(self.current_block, new_cr):
                #再把坐标给判断程序看合不合规
                self.current_block['cr'] = new_cr
                #修改cr

    def move_right(self,event):
        if self.current_block is not None:
            c, r = self.current_block['cr']
            new_cr = [c + 1, r]
            if self.canvas.is_valid_position(self.current_block,new_cr):
                self.current_block['cr'] = new_cr

    def move_down(self,event):
        if self.current_block is not None:
            c, r = self.current_block['cr']
            new_cr =[c,r+1]
            if self.canvas.is_valid_position(self.current_block,new_cr):
                self.current_block['cr'] = new_cr
    
    def xuan_z(self,event):
        if self.current_block is None:
            return
        else:
            cells = self.current_block['pattern_list']  #取出各个方块类型的坐标
            cs = [c for c,r in cells]  #将列坐标取出
            rs = [r for c,r in cells]  #将行坐标取出
            center_x = (min(cs) + max(cs)) // 2  #求方块的中心列坐标
            center_y = (min(rs) + max(rs)) // 2  #求方块的中心行坐标
            old_shape = cells #记录方块原来位置
            new_list = [(-(r - center_y) + center_x,(c - center_x) + center_y) for c,r in old_shape]            
            if not self.canvas.is_xuan(self.current_block['cr'][0],new_list):
            #触发旋转穿墙，调整原点位置，分左右两种穿墙情况
                c=self.current_block['cr'][0]
                if c<10:
                    while self.canvas.is_xuan(c,new_list) != True:
                        c+=1
                else:
                    while self.canvas.is_xuan(c,new_list) != True:
                        c-=1
                self.current_block['cr'][0]=c
            self.current_block['pattern_list'] = new_list  #记录新方块位置
            
    def run(self):
        self.refresh()
        self.window.mainloop()


if __name__ == "__main__":
    game = Tetris()  #实例化Tetris类
    game.run()
    







 

 




 

 
