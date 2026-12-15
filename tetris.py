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
        self.init_board()

        #12.15添加得分功能
        self.score = 0
        self.window.title("俄罗斯方块得分：0")


    def refresh(self):
        self.canvas.canvas.delete("all")  # 先清空所有的内容
        self.canvas.draw_background(self.canvas.canvas)  # 重新绘制画板
        self.draw_fixed_blocks()
        
        
        if self.current_block is None:
            block_obj = block.Block({})
            self.current_block = block_obj.generate_block()
            self.canvas.draw_block_motion(self.canvas, self.current_block,[0,0])
            
            
        else:
        #12.15修改此处，加入方块碰撞
            c,r = self.current_block['cr']
            next_cr = [c,r+1]
            if(self.canvas.is_valid_position(self.current_block,next_cr)and not self.is_board_collision(0,1)):
                #只有满足边界检测和方块检测的方块才允许下落
                self.current_block = self.canvas.draw_block_motion( self.canvas.canvas,self.current_block,[0,1])
            else:
                self.fix_block()
                #不允许下落的记录到棋盘上

                #12.15新添加得分
                lines = self.clear_block()
                self.score += lines * 100
                self.window.title("俄罗斯方块得分：" + str(self.score))

                self.current_block = None
        self.window.update()
        self.window.after(config.time_update,self.refresh)

            

             
    def move_left(self,event):
    #12.15加入方块检测
        if self.current_block is not None:
            c, r = self.current_block['cr']
            new_cr = [c - 1, r]
            #先得到预计坐标
            if (self.canvas.is_valid_position(self.current_block, new_cr) and not self.is_board_collision(-1,0)):
                #再把坐标给判断程序看合不合规
                self.current_block['cr'] = new_cr
                #修改cr

    def move_right(self,event):
    #12.15加入方块检测
        if self.current_block is not None:
            c, r = self.current_block['cr']
            new_cr = [c + 1, r]
            if (self.canvas.is_valid_position(self.current_block,new_cr) and not self.is_board_collision(-1,0)):
                self.current_block['cr'] = new_cr

    def move_down(self,event):
    #12.15加入方块检测
        if self.current_block is not None:
            c, r = self.current_block['cr']
            new_cr =[c,r+1]
            if (self.canvas.is_valid_position(self.current_block,new_cr) and not self.is_board_collision(0,1)):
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
    def init_board(self):
            self.board = [[0]*config.column for _ in range(config.row)]
            #创建一个棋盘用以记录方块的占位情况，好方便后面做堆叠
    def get_block_positions(self):
            positions = []
            #positions用来存储各个方块的实际位置信息，并在函数结尾返回
            pattern_list = self.current_block['pattern_list']
            cr = self.current_block['cr']
            for c,r in pattern_list:
                cture = c + cr[0]
                rture = r + cr[1]
                positions.append((cture,rture))
            return positions
    def fix_block(self):
            #该函数用来将那些应该停住的方块记录到上面生成的棋盘中
            positions = self.get_block_positions()

            
            for c,r in positions:
                self.board[r][c] = 1


    def clear_block(self):
                new_board = []  #创建新的画板来保存留下来的行
                for row in self.board:
                     has_empty = False
                     for cell in row:
                          if cell == 0:
                               has_empty = True
                               break
                     if has_empty:
                          new_board.append(row)

                cleared = config.row - len(new_board)  #记录需要消除的行数
                for blank_range in range(cleared):
                    new_row = [0] * config.column
                    new_board.insert(0,new_row) #将新的空行加在画板的最上方
                self.board = new_board
                return cleared 
                         

            
    def is_board_collision(self,dc,dr):
            #该函数用来测试如果方块进行dc或者dr的移动操作后方块之间会不会发生碰撞，以及会不会出界的问题，true表示会出，false则不会
            positions = self.get_block_positions()

            for c,r in positions:
                new_c = c + dc
                new_r = r + dr
                if new_c < 0 or new_c >= config.column:
                    return True
                #当新坐标出界，返回true，表示会出问题
                if new_r < 0 or new_r >= config.row:
                    return True
                #同样是出界问题
                if self.board[new_r][new_c] !=0:
                    return True
                #棋盘上不为零表示这个地方有方块了，返回true
            return False
        #一切顺利，返回false，表示不会出问题
    def draw_fixed_blocks(self):
            #该函数用来根据棋盘情况重绘理应固定的方块
            for r in range(config.row):
                for c in range(config.column):
                    if self.board[r][c] !=0:
                        self.canvas.draw_block(self.canvas.canvas,c,r,color = "blue")
                        

            
    def run(self):
        self.refresh()
        self.window.mainloop()


if __name__ == "__main__":
    game = Tetris()  #实例化Tetris类
    game.run()
    







 

 




 

 
