from pickup import Pickup

class Coin(Pickup):
    def __init__(self, x, y, size_type):
        super().__init__(x, y, 'coin', size_type)
