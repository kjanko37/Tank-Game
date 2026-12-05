class Map:
    def __init__(self,filename):
        """Opens csv file and turns contents into a 2d list representing the map"""
        self.grid=[]
        with open(filename,newline="") as fp:
            for r in fp:
                map_row=[]
                for cell in r.strip().split(","):
                    map_row.append(cell.strip())
                self.grid.append(map_row)
        self.rows=len(self.grid)
        self.cols=len(self.grid[0])

    def get_cell(self,x,y):
        """Returns 0 or 1 at the position x and y"""
        return self.grid[y][x]

    def set_cell(self,x,y,value):
        """Update the map with new value"""
        self.grid[y][x]=value

    def is_inside(self,x,y):
        """Returns true if (x,y) is within the map"""
        return 0<=x<self.cols and 0<=y<self.rows

    def is_walkable(self,x,y):
        """Returns true if (x,y) is walkable; ie, not a wall"""
        return self.is_inside(x,y) and self.grid[y][x]!="1"