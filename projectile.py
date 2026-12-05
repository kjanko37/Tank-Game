from map import Map
class Projectile:
    def __init__(self,x,y,game_map:Map,p1,p2,direction):
        """input starting x and y, game map as map type, the two players, and starting direction"""
        ##p1 and p2 are players
        self.x=x
        self.y=y
        self.in_motion=game_map.is_walkable(self.x,self.y) and (self.x !=p1.x and self.y !=p1.y) and (self.x!=p2.x and self.y!=p2.y)
        self.direction = direction

    def move(self, game_map):
        """Moves the projectile in its direction and returns a list with the change in coordanates.
        Leaves a trail of '3' tiles"""
        if game_map.is_walkable(self.x, self.y):
                game_map.set_cell(self.x, self.y, "3")
        if self.direction=="Up":
            self.y-=1
            return [0, -1]
        elif self.direction=="Down":
            self.y+=1
            return [0, 1]
        elif self.direction=="Left":
            self.x-=1
            return [-1,0]
        elif self.direction=="Right":
            self.x+=1
            return [1,0]
        