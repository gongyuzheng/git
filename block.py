import random
from config import column,pattern_list

class Block:
    def __init__(self,block_dict):
        self.block_dict = block_dict

    def generate_block(self):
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
        self.block_dict = new_block
        return self.block_dict
