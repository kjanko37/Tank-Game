from Player import *
from projectile import *

class Manager():
    def __init__(self, black, white):
        """Input the players for the game, will keep them in a list
        Also has an empty list for bullets"""
        self.players = [black, white]
        self.bullets = []