from functools import lru_cache, reduce
from random import shuffle

import numpy as np
class Block:

    def __init__(self, template:list[list[list[int]]], name:str) -> None:
        self.template = np.array(template)
        self.name = name

    def print(self):
        print(self.name)
        for vlak in self.template:
            print(vlak)

    def draai_x(self):
        new_template = np.rot90(self.template,1,(2,1))
        return Block(new_template, self.name+ "X")

    def draai_y(self):
        new_template = np.rot90(self.template, 1, (2, 0))
        return Block(new_template, self.name + "Y")

    def draai_z(self):
        new_template = np.rot90(self.template, 1, (1, 0))
        return Block(new_template, self.name + "Z")

    def variants(self):
        x = self

        for i in range(4):
            y = x
            for j in range(4):
                z = y
                for k in range(4):
                    yield z
                    z = z.draai_z()
                y = y.draai_y()
            x = x.draai_x()

    def __eq__(self, other):
        if not other.template.shape == self.template.shape:
            return False
        return np.all(self.template == other.template)

    def __hash__(self):
        return hash(str(self.template))

    @lru_cache()
    def unique_variants(self) -> list["Block"]:
        sets = {}
        for var in self.variants():
            sets.setdefault(var, []).append(var)
        return [min(v, key=lambda x:x.name) for v in sets.values()]

    def translate(self, to: tuple[int,int,int]) -> "Block | None" :
        dims = np.array(self.template.shape)
        limit = np.array([4,4,4])
        pad = limit-dims
        if np.any(to > pad):
            return None
        out = np.pad(self.template, ((0,pad[0]), (0,pad[1]), (0,pad[2])))
        out = np.roll(out,to, (0,1,2))
        return Block(out, self.name+str(to))

    @lru_cache
    def points_on_bottom(self) -> list[tuple[int,int,int]]:
        last = []
        for z in range(self.template.shape[0]):
            out = []
            layer = self.template[z]
            for y in range(self.template.shape[1]):
                for x in range(self.template.shape[2]):
                    if layer[y][x]>0:
                        out.append(np.array((z,y,x)))
            if not out:
                break
            last = out
        return last



for variant in Block([[[0,1,0],[1,1,1],[0,0,1]]], "LT").unique_variants():
    variant.print()
