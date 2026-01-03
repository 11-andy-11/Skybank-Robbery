from pickup import Pickup

class HealthPack(Pickup):
    def __init__(self, x, y, size_type):
        super().__init__(x, y, 'health', size_type)
