class Player:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.health=5

    def move(self, direction, game_map):
        next_x = self.x
        next_y = self.y

        if direction == "Up" or direction=="w":
            next_y -= 1
        elif direction == "Down" or direction=="s":
            next_y += 1
        elif direction == "Left" or direction =="a":
            next_x -= 1
        elif direction == "Right" or direction =="d":
            next_x += 1
        else:
            return False

        if game_map.is_walkable(next_x, next_y):
            game_map.set_cell(self.x, self.y, "2")
            self.x = next_x
            self.y = next_y
            return True
        return False

    def take_damage(self,dmg):
        self.health-=dmg

    def get_x(self):
        return self.x
    def get_y(self):
        return self.y