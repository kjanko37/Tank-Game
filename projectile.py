from map import Map
class Projectile:
    def __init__(self,x,y,game_map:Map,p1,p2,direction,tag):
        ##p1 and p2 are players
        self.x=x
        self.y=y
        self.in_motion=game_map.is_walkable(self.x,self.y) and (self.x !=p1.x and self.y !=p1.y) and (self.x!=p2.x and self.y!=p2.y)
        self.tag= tag ##in the other game the color is a tag we can delete players based on. how do that 4 projectiles ?  more than 1 at a time
        self.direction = direction

    def move(self, game_map):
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
        