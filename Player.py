class Player:
    def __init__(self,x,y):
        """Input players starting x and y
        Also contains: health, direction (Up, Down, Left, Right), and the players images"""
        self.x=x
        self.y=y
        self.health=1
        self.image = 'blacktankright.ppm'
        self.direction = 'Right'
        self.upimage = 'blacktankup.ppm'
        self.downimage = 'blacktankdown.ppm'
        self.leftimage = 'blacktankleft.ppm'
        self.rightimage = 'blacktankright.ppm'

    def move(self, direction, game_map):
        """Moves the player according to keypress, updates image, updates direction
        Leaves a trail of '2'  tiles"""
        next_x = self.x
        next_y = self.y

        if direction == "Up" or direction =="w":
            next_y -= 1
            self.image = self.upimage
            self.direction = 'Up'
        elif direction == "Down" or direction=="s":
            next_y += 1
            self.image = self.downimage
            self.direction = 'Down'
        elif direction == "Left" or direction =="a":
            next_x -= 1
            self.image = self.leftimage
            self.direction = 'Left'
        elif direction == "Right" or direction =="d":
            next_x += 1
            self.image = self.rightimage
            self.direction = 'Right'
        else:
            return False

        if game_map.is_walkable(next_x, next_y):
            game_map.set_cell(self.x, self.y, "2")
            self.x = next_x
            self.y = next_y
            return True
        return False

    def take_damage(self,dmg):
        """lowers health by damage inputed"""
        self.health-=dmg

    def bullet_place(self):
        """Returns the coordanates (in a list) of the tile in front of the tank"""
        if self.direction=="Up":
            return [self.x,self.y-1]
        elif self.direction=="Down":
            return [self.x,self.y+1]
        elif self.direction =="Left":
            return [self.x-1,self.y]
        elif self.direction =="Right":
            return [self.x+1,self.y]
            
    
class Black(Player):
   pass

class White(Player):
    def __init__(self,x,y):
        """Input x and y, has white tank images and a different starting direction, otherwise a normal player"""
        super().__init__(x,y)
        self.image = 'whitetankright.png'
        self.direction = 'Left'
        self.upimage = 'whitetankup.png'
        self.downimage = 'whitetankdown.png'
        self.leftimage = 'whitetankleft.png'
        self.rightimage = 'whitetankright.png'

    