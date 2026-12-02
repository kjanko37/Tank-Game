from tkinter import *
from map import Map
from Player import *

def rules(canvas):
    canvas.delete("text")
    canvas.delete("button")

    canvas.create_text(500, 125, text="You shoot the other guy till they die!", tags="text")
    back_button = Button(canvas, text="Go back!", command=lambda: start(canvas))
    
    canvas.create_window(450,255,width=90,height=35, anchor='nw', window=back_button, tags="button")

def draw_map(canvas, map_canvas, game_map, cell_width, cell_height):
    canvas.delete('map')
    for ri in range(game_map.rows):
            for ci in range(game_map.cols):
                cell=game_map.get_cell(ci,ri)
                if cell=="0":
                    color="pink"
                elif cell=="1":
                    color="maroon"
                elif cell=="2":
                     color="blue"
                x0=ci*cell_width
                y0=ri*cell_height
                x1=x0+cell_width
                y1=y0+cell_height
                map_canvas.create_rectangle(x0,y0,x1,y1,fill=color,outline='maroon',tags='map')
    canvas.create_window(150,100,width=1000,height=900, anchor='nw', window=map_canvas, tags="mapwindow")

def draw_player(map_canvas, player, cell_width, cell_height):
     player_north=PhotoImage(file="blacktankup.png")
     player_south=PhotoImage(file="blacktankdown.png")
     player_east=PhotoImage(file="blacktankright.png")
     player_west=PhotoImage(file="blacktankleft.png")
     map_canvas.create_rectangle(player.x*cell_width,
                                 player.y*cell_height,
                                 player.x*cell_width+cell_width,
                                 player.y*cell_height+cell_height,
                                 fill="black",
                                 outline='maroon',
                                 tags='map')

def move_player(event,canvas, player, game_map, cell_width, cell_height):
     player.move(event.keysym, game_map)
     draw_map(canvas, map_canvas, game_map, cell_width, cell_height)
     draw_player(map_canvas, player,cell_width,cell_height)

def play(canvas, map_canvas):
    canvas.delete("text")
    canvas.delete("button")

    game_map=Map('map.csv')
    cell_width=700/game_map.cols
    cell_height=700/game_map.rows

    draw_map(canvas, map_canvas, game_map, cell_width, cell_height)
    canvas.create_window(150,100,width=1000,height=900, anchor='nw', window=map_canvas, tags="mapwindow")
    draw_player(map_canvas, player,cell_width,cell_height)

    canvas.create_text(250, 20, text="Player:", tags="text")
    canvas.create_text(250, 50, text="0", tags="score" "text")
    canvas.create_text(750, 20, text="Puter:", tags="text")
    canvas.create_text(750, 50, text="0", tags="score" "text")


def start(canvas):
    canvas.delete("text")
    canvas.delete("button")

    canvas.create_text(500, 125, text="Welcome to Maze Fight!", tags="text")

    play_button = Button(canvas, text="Play!", command=lambda: play(canvas, map_canvas))
    rules_button = Button(canvas, text="Rules!", command=lambda: rules(canvas))

    canvas.create_window(450,255,width=90,height=35, anchor='nw', window=play_button, tags="button")
    canvas.create_window(450,300,width=90,height=35, anchor='nw', window=rules_button, tags="button")

window = Tk()
window.title("Maze Fight")
window.geometry("1000x1000")
window.minsize(300,300)

game_map=Map('map.csv')
cell_width=700/game_map.cols
cell_height=700/game_map.rows
player=Player(1,1)

canvas = Canvas(window, width=1000, height=1000, highlightthickness=0)
canvas.place(x=0, y=0)
start(canvas)

#invisible map to make mapping easier later
map_canvas = Canvas(canvas, width=1000, height=900, highlightthickness=0)

draw_player(canvas, player, cell_width, cell_height)

window.bind("<KeyPress>",lambda event: move_player(event, canvas, player, game_map, cell_width, cell_height))

window.mainloop()
