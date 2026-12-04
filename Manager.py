from Player import *
from projectile import *

class Manager():
    def __init__(self, black, white):
        self.players = [black, white]
        self.bullets = []