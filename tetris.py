import tkinter as tk
import config
import board
import block

class Tetris:
    def __init__(self):
        self.window =tk.Tk()
        self.canvas = board.Canvas(self.window)
        self.current_block = None  #将下落的方块初始化为空

    def refresh(self):
        self.canvas.canvas.delete("all")  # 先清空所有的内容
        self.canvas.draw_background(self.canvas.canvas)  # 重新绘制画板
        
        
        if self.current_block is None:
            block_obj = block.Block({})
            self.current_block = block_obj.generate_block()
            self.canvas.draw_block_motion(self.canvas, self.current_block,[0,0])
            
        else:
            self.current_block = self.canvas.draw_block_motion(self.canvas.canvas, self.current_block,[0,1])
        self.window.update() 
        self.window.after(config.time_update, self.refresh) # 不断递归执行对窗口的定时刷新

    def run(self):
        self.refresh()
        self.window.mainloop()

if __name__ == "__main__":
    game = Tetris()  #实例化Tetris类
    game.run()








 

 