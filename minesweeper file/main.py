from tkinter import *
import cell
import settings
import utils


root =Tk()
# override the setting of the window
root.configure(bg='black')
root.geometry(f'{settings.WIDTH}x{settings.HEIGHT}')
root.title('Minesweeper')
root.resizable(False, False)

top_frame = Frame(
    root,
    bg='black',
    width=settings.WIDTH,
    height=utils.height_prct(120)
)
top_frame.place(x=0, y=0)

game_title = Label(
    top_frame,
    bg='black',
    fg='white',
    text='Minesweeper',
    font=('Times New Roman', 48)
)
game_title.place(
    x=utils.width_prct(40),
    y=utils.height_prct(5)
)

left_frame = Frame(
    root,
    bg='black',
    width=utils.width_prct(25),
    height=utils.height_prct(75)
)
left_frame.place(x=0, y=utils.height_prct(25))

center_frame = Frame(
    root,
    bg='black',
    width=utils.width_prct(75),
    height=utils.height_prct(75)
)
center_frame.place(
    x=utils.width_prct(30), 
    y=utils.height_prct(25),
)

for x in range(settings.GRID_SIZE): 
    for y in range(settings.GRID_SIZE):
        c = cell.Cell(x,y)
        c.Create_btn_object(center_frame)
        c.cell_btn_object.grid(
            column=x, row=y
        )
#Call the label from the cell class
cell.Cell.create_cell_count_label(left_frame)
cell.Cell.cell_count_label_object.place(
    x=0, y=0
)

# 💣 mines initialization (ONLY ONCE)
cell.Cell.randomize_mines()

# debug (optional)
for c in cell.Cell.all:
    print(c.is_mine)

# start game
root.mainloop()
