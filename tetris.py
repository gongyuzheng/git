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

    #12.10
    def xuan_z(self,event):
        if self.current_block is not None:
            plist=self.current_block['pattern_list']
            new_list=[]
            for i,j in plist:
                temp=i
                i=-j
                j=temp
                new_list.append((i,j))
        self.current_block['pattern_list']=new_list

    
    def run(self):
        self.refresh()
        self.window.mainloop()


if __name__ == "__main__":
    game = Tetris()  #实例化Tetris类
    game.run()








 

 
