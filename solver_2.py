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
        for var in trapje.variants():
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



trapje = Block([[[0,1,1],[1,1,0],[1,0,0]]], name="trapje")

flat = Block([[[1,1,1,1]]],"flat")

all = [
    Block([[[0,1,1],[1,1,0],[1,0,0]]], name="trapje"),
    Block([[[0,1,0],[1,1,1],[0,1,0]]], "kruisje"),
    Block([[[1,1],[0,1]],[[0,0],[0,1]]],"hoekje"),
    Block([[[0,1,0],[1,1,1],[0,0,1]]], "LT"),
    Block([[[1,1,1,],[1,0,0,]],[[0,0,0],[1,0,0]]], "L1"),
    Block([[[1,1,1,],[0,0,1]],[[0,0,1],[0,0,0]]], "L2"),
    Block([[[1, 1, 1, ], [0, 0, 1]], [[1, 0, 0], [0, 0, 0]]], "L3"),
    Block([[[1, 1, 1, ], [0, 0, 1]], [[0, 1, 0], [0, 0, 0]]], "L4"),
    Block([[[1,1,0],[0,1,1]],[[0,1,0],[0,0,0]]], "Z1"),
    Block([[[1,1,0],[0,1,1]],[[0,0,0],[0,0,1]]], "Z2"),
    Block([[[1,1,0],[0,1,1]],[[0,0,0],[0,0,1]]], "Z3"),
    Block([[[0,1,0],[0,1,1]],[[1,1,0,],[0,0,0]]], "Z3D"),
    Block([[[1,1,1],[0,1,0],[0,1,0],[0,0,0]]],"T"),
]



inp =np.ndarray((4,4,4))
inp.fill(0)

zero = np.array((0,0,0))



iterations = {x:0 for x in range(len(all))}
all_iterations = 0
def fill(in_array, pieces, next_open, level = 0) -> bool:
    global all_iterations
    piece = pieces[level]
    for variant in piece.unique_variants():
        for positions in np.nonzero(in_array == 0):
            iterations[level] += 1
            all_iterations += 1
            if all_iterations % 1000 == 0:
                print(iterations)
            new_piece = variant.translate(move)
            if not new_piece:
                continue
            next_array = in_array+new_piece.template
            if np.any(next_array>1):
                continue
            if level == 12:
                breakpoint()
            open = last_open(next_array, next_open)
            if open is None:
                return True
            found = fill(next_array,others,open, level=level+1)

            if found:
                print(new_piece.name)
                return True
    return False

shuffle(all)

space = sum(len(piece.unique_variants()) for piece in all)
print(space)

fill(inp, all, np.array((3,3,3)))
#print(last_open(inp,  np.array((2,3,3))))
