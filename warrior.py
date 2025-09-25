from weapon import Sword, Bomb, Arrow

class Warrior:
    def __init__(self, kind, wid, life, atk, side, r=0, loyalty=0):
        self.kind = kind
        self.id = wid
        self.life = life
        self.atk = atk
        self.side = side
        self.city = 0 if side == "red" else None
        self.weapons = []
        self.loyalty = loyalty
        w = wid % 3
        if kind == "dragon" or kind == "iceman":
            if w == 0:
                self.weapons.append(Sword(atk // 5))
            elif w == 1:
                self.weapons.append(Bomb())
            else:
                self.weapons.append(Arrow(r))
        elif kind == "ninja":
            w2 = (wid + 1) % 3
            weapons_map = {0: Sword(atk // 5), 1: Bomb(), 2: Arrow(r)}
            self.weapons.append(weapons_map[w])
            self.weapons.append(weapons_map[w2])
    
    def move(self, n):
        if self.side == "red":
            self.city += 1
            if self.city > n + 1:
                self.city = n + 1
        else:
            if self.city is None:
                self.city = n + 1
            self.city -= 1
            if self.city < 0:
                self.city = 0