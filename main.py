from tkinter import *
from map import Map
from Player import *
from projectile import *
from Manager import *

def rules(canvas):
    """Takes the screen from displaying the start screen to displaying the controls"""
    canvas.delete("text")
    canvas.delete("button")

    canvas.create_text(500, 125, text="Black tank moves with WASD and shoots with Q!", tags="text")
    canvas.create_text(500, 145, text="White tank moves with IJKL and shoots with N!", tags="text")
    back_button = Button(canvas, text="Go back!", command=lambda: start(canvas))
    
    canvas.create_window(450,255,width=90,height=35, anchor='nw', window=back_button, tags="button")

def draw_map(canvas, map_canvas, game_map, cell_width, cell_height):
    """Deletes any existing map, redraws each tile in the map, displays new map"""
    #delete prev map
    map_canvas.delete('map')
    canvas.delete('mapwindow')
    #draw each square
    for ri in range(game_map.rows):
            for ci in range(game_map.cols):
                cell=game_map.get_cell(ci,ri)
                #walkable
                if cell=="0":
                    color="pink"
                #wall
                elif cell=="1":
                    color="maroon"
                #already walked on, also walkable
                elif cell=="2":
                     color="blue"
                #bullet on
                elif cell =="3":
                    color='lightblue'
                x0=ci*cell_width
                y0=ri*cell_height
                x1=x0+cell_width
                y1=y0+cell_height
                map_canvas.create_rectangle(x0,y0,x1,y1,fill=color,outline='maroon',tags='map')
    #put the map in the map_canvas
    canvas.create_window(150,100,width=1000,height=900, anchor='nw', window=map_canvas, tags="mapwindow")

def draw_player(map_canvas, player, cell_width, cell_height):
    """Deletes prev itteration of the player icon and creates the new one"""
    map_canvas.delete(player)
    #the file name is stored in the player classes
    image = PhotoImage(file=player.image)
    #this label stuff is to make sure Tkinter doesn't eat the image
    label = Label(map_canvas, image = image)
    label.image = image

    map_canvas.create_image(player.x*cell_width,
                            player.y*cell_height,
                            image = image,
                            anchor = 'nw',
                            tags = player)

# def move_player(event,canvas, player, otherplayer, game_map, cell_width, cell_height, shot):
#      #If statments so we only do one thing!
#      if event.keysym == "w" or event.keysym == "a" or event.keysym == "s" or event.keysym == "d":
#         player.move(event.keysym, game_map)
#      if event.keysym == "Up" or event.keysym == "Down" or event.keysym == "Left" or event.keysym == "Right":
#         otherplayer.move(event.keysym, game_map)
#      #projectile test
#      if event.keysym == "q":
#           shoot(player, otherplayer, shot)
#      #then everything is redrawn
     

def move_W(player,game_map):
    """Moves input player up and refreshes the map"""
    player.move("w", game_map)
    redraw_all()
def move_A(player,game_map):
    """Moves input player left and refreshes the map"""
    player.move("a",game_map)
    redraw_all()
def move_S(player,game_map):
    """Moves input player down and refreshes the map"""
    player.move("s",game_map)
    redraw_all()
def move_D(player,game_map):
    """Moves input player right and refreshes the map"""
    player.move("d",game_map)
    redraw_all()


def redraw_all():
    """Redraws the map, both players, and any bullets"""
    draw_map(canvas, map_canvas, game_map, cell_width, cell_height)
    draw_player(map_canvas, playerb,cell_width,cell_height)
    draw_player(map_canvas, playerw,cell_width,cell_height)
    draw_bullet()

def redraw_score():
    """Deletes prev score and displays the current one"""
    canvas.delete("score")
    canvas.create_text(250, 50, text=str(playerb.health), tags="score")
    canvas.create_text(750, 50, text=str(playerw.health), tags="score")

def move_bullet():
    """Moves any and all bullets one tile in their direction of movement
        Removes bullets when they hit a wall or deal damage
        Calls the damage method of the hit player when their positions are equal
        Ends the game if either player is at 0 health
        """
    for bullet in manager.bullets:
        bullet.move(game_map)
        #damage if player, die if wall
        if bullet.in_motion == False:
            if game_map.is_walkable(bullet.x, bullet.y) == False:
                manager.bullets.remove(bullet)
            elif (bullet.x == playerb.x and bullet.y == playerb.y):
                playerb.take_damage(1)
                manager.bullets.remove(bullet)
                redraw_score()
            elif (bullet.x == playerw.x and bullet.y == playerw.y):
                playerw.take_damage(1)
                manager.bullets.remove(bullet)
                redraw_score()
        if playerb.health == 0 or playerw.health == 0:
                end()
        else:
            redraw_all()
    if not(manager.bullets == []):
        bullet_loop = window.after(100, move_bullet)

def play(canvas, map_canvas):
    """When the play button is pressed draws the map, the players, and the score for the first time"""
    #delete the start screen
    canvas.delete("text")
    canvas.delete("button")

    game_map=Map('map.csv')
    cell_width=700/game_map.cols
    cell_height=700/game_map.rows

    draw_map(canvas, map_canvas, game_map, cell_width, cell_height)
    canvas.create_window(150,100,width=1000,height=900, anchor='nw', window=map_canvas, tags="mapwindow")
    draw_player(map_canvas, playerb ,cell_width,cell_height)
    draw_player(map_canvas, playerw ,cell_width,cell_height)

    canvas.create_text(250, 20, text="BlackTank:", tags="text")
    canvas.create_text(250, 50, text=str(playerb.health), tags="score")
    canvas.create_text(750, 20, text="WhiteTank:", tags="text")
    canvas.create_text(750, 50, text=str(playerw.health), tags="score")

def start(canvas):
    """Displays the start screen"""
    canvas.delete("text")
    canvas.delete("button")

    canvas.create_text(500, 125, text="Welcome to Maze Fight!", tags="text")

    play_button = Button(canvas, text="Play!", command=lambda: play(canvas, map_canvas))
    rules_button = Button(canvas, text="Rules!", command=lambda: rules(canvas))

    canvas.create_window(450,255,width=90,height=35, anchor='nw', window=play_button, tags="button")
    canvas.create_window(450,300,width=90,height=35, anchor='nw', window=rules_button, tags="button")

def shoot(player, otherplayer):
     """Creates a bullet, adds it to manager, draws it for the first time, and activates the movement loop"""
     #create bullet
     place = player.bullet_place()
     bullet = Projectile(place[0], place[1], game_map, player, otherplayer, player.direction)
     manager.bullets.append(bullet)
     #draws it
     draw_bullet()
     #start bullet movement cycle
     move_bullet()

def end():
    """Clears the screen, ends bullet loop, displays winner and looser"""
    manager.bullets = []
    map_canvas.destroy()
    canvas.delete("score")
    canvas.delete("text")
    #unbind all them buttons so it does not throw errors if you try to keep moving!
    window.unbind("w")
    window.unbind("a")
    window.unbind("s")
    window.unbind("d")
    window.unbind("i")
    window.unbind("k")
    window.unbind("j")
    window.unbind("l")
    window.unbind("q")
    window.unbind("n")

    if playerb.health == 0:
        dead = "Black"
        winner = "White"
    elif playerw.health == 0:
        dead = "White"
        winner = "Black"

    canvas.create_text(450, 300, text=f"{dead} tank dies! {winner} tank wins!", tags="text")
    canvas.delete("score")


def draw_bullet():
    """Draws all bullets in the manager on the map canvas"""
    map_canvas.delete('bullet')
    #draw bullet
    for bullet in manager.bullets:
        map_canvas.create_rectangle(bullet.x*cell_width,
                                    bullet.y*cell_height,
                                    bullet.x*cell_width+cell_height,
                                    bullet.y*cell_height+cell_height,
                                    fill = "red",
                                    tags = "bullet")


window = Tk()
window.title("Maze Fight")
window.geometry("1000x1000")
window.minsize(300,300)

game_map=Map('map.csv')
cell_width=700/game_map.cols
cell_height=700/game_map.rows
playerb=Black(1,1)
playerw=White(28,28)
manager = Manager(playerb, playerw)
#no bullets in play
shot = False


canvas = Canvas(window, width=1000, height=1000, highlightthickness=0)
canvas.place(x=0, y=0)
start(canvas)

#invisible map to make mapping easier later
map_canvas = Canvas(canvas, width=1000, height=900, highlightthickness=0)

#event listener for player movement
#window.bind("<KeyPress>",lambda event: move_player(event, canvas, playerb, playerw,game_map, cell_width, cell_height,shot))
window.bind("w", lambda event:move_W(playerb,game_map))
window.bind("a", lambda event:move_A(playerb,game_map))
window.bind("s", lambda event:move_S(playerb,game_map))
window.bind("d",lambda event:move_D(playerb,game_map))
window.bind("i", lambda event:move_W(playerw,game_map))
window.bind("k", lambda event:move_S(playerw,game_map))
window.bind("j", lambda event:move_A(playerw,game_map))
window.bind("l", lambda event:move_D(playerw,game_map))
window.bind("q", lambda event:shoot(playerb,playerw))
window.bind("n", lambda event:shoot(playerw,playerb))
window.mainloop()
