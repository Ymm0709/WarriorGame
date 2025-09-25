class Weapon:
    def __init__(self, wid):
        self.id = wid

class Sword(Weapon):
    def __init__(self, atk):
        super().__init__(0)
        self.atk = atk

class Bomb(Weapon):
    def __init__(self):
        super().__init__(1)

class Arrow(Weapon):
    def __init__(self, atk, uses=3):
        super().__init__(2)
        self.atk = atk
        self.uses = uses
