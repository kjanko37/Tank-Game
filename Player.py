class Player:
    def __init__(self,x,y):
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
        self.health-=dmg

    def bullet_place(self):
        if self.direction=="Up":
            return [self.x,self.y-1]
        elif self.direction=="Down":
            return [self.x,self.y+1]
        elif self.direction =="Left":
            return [self.x-1,self.y]
        elif self.direction =="Right":
            return [self.x+1,self.y]
            
    
class Black(Player):
    def move(self, direction, game_map):
        next_x = self.x
        next_y = self.y
        
        if direction=="w":
            next_y -= 1
            self.image = self.upimage
            self.direction = 'Up'
        elif direction=="s":
            next_y += 1
            self.image = self.downimage
            self.direction = 'Down'
        elif direction =="a":
            next_x -= 1
            self.image = self.leftimage
            self.direction = 'Left'
        elif direction =="d":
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

class White(Player):
    def __init__(self,x,y):
        super().__init__(x,y)
        self.image = 'whitetankright.png'
        self.direction = 'Right'
        self.upimage = 'whitetankup.png'
        self.downimage = 'whitetankdown.png'
        self.leftimage = 'whitetankleft.png'
        self.rightimage = 'whitetankright.png'

    def move(self, direction, game_map):
            next_x = self.x
            next_y = self.y
            
            if direction=="Up":
                next_y -= 1
                self.image = self.upimage
                self.direction = 'Up'
            elif direction=="Down":
                next_y += 1
                self.image = self.downimage
                self.direction = 'Down'
            elif direction =="Left":
                next_x -= 1
                self.image = self.leftimage
                self.direction = 'Left'
            elif direction =="Right":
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
