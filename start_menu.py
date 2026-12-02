from tkinter import *
from map import Map
from Player import *

def rules(canvas):
    canvas.delete("text")
    canvas.delete("button")

    canvas.create_text(500, 125, text="You shoot the other guy till they die!", tags="text")
    back_button = Button(canvas, text="Go back!", command=lambda: start(canvas))
    
    canvas.create_window(450,255,width=90,height=35, anchor='nw', window=back_button, tags="button")

def draw_map(map_canvas, game_map, cell_width, cell_height):
    map_canvas.delete('map')
    for ri in range(game_map.rows):
            for ci in range(game_map.cols):
                cell=game_map.get_cell(ci,ri)
                if cell=="0":
                    color="pink"
                elif cell=="1":
                    color="maroon"
                x0=ci*cell_width
                y0=ri*cell_height
                x1=x0+cell_width
                y1=y0+cell_height
                map_canvas.create_rectangle(x0,y0,x1,y1,fill=color,outline='maroon',tags='map')

def draw_player(root):
     player_north=PhotoImage(file="tank_north")
     player_south=PhotoImage(file="south")
     player_east=PhotoImage(file="tank_east")
     player_west=PhotoImage(file="tank_west")
     player_label= Label(root,player_north)
     player_label.pack()

def draw_projectile(map_canvas,projectile):
     map_canvas.delete(projectile.tag)
     map_canvas.create_rectangle(
        projectile.x*4,
        projectile.y*8,
        projectile.x*8,
        player.y*16,
        fill="red",
        outline="red",tags=projectile.tag+1)
     
def move_player(event,map_canvas, player, game_map, cell_width, cell_height):
     player.move(event.keysym, game_map)
     draw_map(map_canvas, game_map, cell_width, cell_height)
     draw_player(map_canvas, player,cell_width,cell_height)
def play(canvas):
    canvas.delete("text")
    canvas.delete("button")

    #GO MAKE THE MAP
    map = Canvas(canvas, width=1000, height=900, highlightthickness=0,)
    map.create_rectangle(0,0,1000,900, fill="pink")
    canvas.create_window(0,100,width=1000,height=900, anchor='nw', window=map, tags="map")

    canvas.create_text(250, 10, text="Player:", tags="text")
    canvas.create_text(750, 10, text="Puter:", tags="text")
    draw_map(map,game_map,cell_width,cell_height)


def start(canvas):
    canvas.delete("text")
    canvas.delete("button")

    canvas.create_text(500, 125, text="Welcome to Maze Fight!", tags="text")

    play_button = Button(canvas, text="Play!", command=lambda: play(canvas))
    rules_button = Button(canvas, text="Rules!", command=lambda: rules(canvas))

    canvas.create_window(450,255,width=90,height=35, anchor='nw', window=play_button, tags="button")
    canvas.create_window(450,300,width=90,height=35, anchor='nw', window=rules_button, tags="button")

window = Tk()
window.title("Maze Fight")
window.geometry("1000x1000")
window.minsize(300,300)
frame=Frame(window)
frame.place(x=0,y=0,width=800,height=1000)
#label isa thing with text in them
game_map=Map('map.csv')
cell_width=800/game_map.cols
cell_height=800/game_map.rows
player=Player(1,1)
canvas = Canvas(window, width=1000, height=1000, highlightthickness=0)
canvas.place(x=0, y=0)
start(canvas)
draw_player(canvas,"tank_north")

window.bind("<KeyPress>",lambda event: move_player(event,canvas,player, game_map, cell_width, cell_height))

window.mainloop()
