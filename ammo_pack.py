from pickup import Pickup

class Ammo(Pickup):
    def __init__(self, x, y, size_type):
        super().__init__(x, y, 'ammo', size_type)
