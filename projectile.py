from map import Map
class Projectile:
    def __init__(self,x,y,game_map,p1,p2):
        ##p1 and p2 are players
        self.x=x
        self.y=y
        self.in_motion=game_map.is_walkable() and (self.x !=p1.get_x() or self.x !=p2.get_x()) and (self.y!=p1.get_y() or self.y!=p2.get_y())
        self.tag=1 ##in the other game the color is a tag we can delete players based on. how do that 4 projectiles ?  more than 1 at a time

    def shoot(self,direction):
        while self.in_motion:
            if direction=="north":
                self.y+=1
            elif direction=="south":
                self.y-=1
            elif direction=="east":
                self.x+=1
            elif direction=="west":
                self.x-=1