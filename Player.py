class Player:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        
    def move(self, direction, game_map):
        next_x = self.x
        next_y = self.y

        if direction == "Up":
            next_y -= 1
        elif direction == "Down":
            next_y += 1
        elif direction == "Left":
            next_x -= 1
        elif direction == "Right":
            next_x += 1
        else:
            return False

        if game_map.is_walkable(next_x, next_y):
            game_map.set_cell(self.x, self.y, "2")
            self.x = next_x
            self.y = next_y
            return True
        return False