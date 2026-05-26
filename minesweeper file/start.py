from tkinter import *
import subprocess
import os
import sys

tree = Tk()
tree.configure(bg='black')
tree.geometry("1280x720")
tree.title("Minesweeper")
tree.resizable(False,False)

title_frame = Frame(tree, bg="black")
title_frame.pack(fill='x', pady=(20, 10))
title_frame.place(x=640, y=180, anchor=CENTER)
title_label = Label(title_frame, 
    text='Minesweeper', 
    bg='black', 
    fg='white', 
    font=('Times New Roman', 48, 'bold')
    )
title_label.pack()

middle_frame = Frame(tree, bg='black')
middle_frame.pack(expand=True)


def create_rounded_rect(canvas, x1, y1, x2, y2, radius=10, **kwargs):
    points = [
        x1 + radius, y1,
        x2 - radius, y1,
        x2, y1,
        x2, y1 + radius,
        x2, y2 - radius,
        x2, y2,
        x2 - radius, y2,
        x1 + radius, y2,
        x1, y2,
        x1, y2 - radius,
        x1, y1 + radius,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, splinesteps=36, **kwargs)

class RoundedButton(Canvas):
    def __init__(self, parent, text, width, height, radius=20, bg='#4CAF50', fg='white', hover_bg=None, command=None, font=('Arial', 14, 'bold')):
        super().__init__(parent, width=width, height=height, bg=parent['bg'], highlightthickness=0, bd=0, relief='flat')
        self.command = command
        self.bg = bg
        self.hover_bg = hover_bg or bg
        self.rect = create_rounded_rect(self, 2, 2, width - 2, height - 2, radius, fill=bg, outline=bg)
        self.text_item = self.create_text(width / 2, height / 2, text=text, fill=fg, font=font)

        self.bind('<Button-1>', self._on_click)
        self.tag_bind(self.rect, '<Button-1>', self._on_click)
        self.tag_bind(self.text_item, '<Button-1>', self._on_click)
        self.bind('<Enter>', self._on_enter)
        self.bind('<Leave>', self._on_leave)
        self.tag_bind(self.rect, '<Enter>', self._on_enter)
        self.tag_bind(self.text_item, '<Enter>', self._on_enter)
        self.tag_bind(self.rect, '<Leave>', self._on_leave)
        self.tag_bind(self.text_item, '<Leave>', self._on_leave)


    def _on_click(self, event):
        if self.command:
            self.command()

    def _on_enter(self, event):
        self.itemconfig(self.rect, fill=self.hover_bg, outline=self.hover_bg)

    def _on_leave(self, event):
        self.itemconfig(self.rect, fill=self.bg, outline=self.bg)


def play_game():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    main_py_path = os.path.join(current_dir, 'main.py')
    subprocess.Popen([sys.executable, main_py_path])
    tree.destroy()

def show_instructions():
    instructions_window = Toplevel(tree)
    instructions_window.configure(bg='black')
    instructions_window.geometry("600x500")
    instructions_window.title("How to Play Minesweeper")
    instructions_window.resizable(False, False)
    instructions_window.transient(tree)
    
    
    
    # Title
    title_frame = Frame(instructions_window, bg="black")
    title_frame.pack(fill='x', pady=(15, 10))
    title_label = Label(title_frame, 
        text='How to Play Minesweeper', 
        bg='black', 
        fg='white', 
        font=('Times New Roman', 24, 'bold')
    )
    title_label.pack()
    
    # Instructions text
    text_frame = Frame(instructions_window, bg='black')
    text_frame.pack(fill='both', expand=True, padx=20, pady=(10, 20))
    
    instructions_text = """
Objective:
Clear all cells without hitting a mine.

How to Play:
• Left-click on a cell to reveal it
• Right-click on a cell to flag/unflag it
• Numbers show how many mines are adjacent to that cell
• If you reveal a mine, the game is over
• Flag all mines and reveal all safe cells to win!

Tips:
• Start by clicking in the center or corners
• Use logic to deduce where mines are
• If a cell shows 0, all adjacent cells are safe
• Flag mines to keep track of them
• Take your time and think strategically!
    """
    
    instructions_label = Label(text_frame,
        text=instructions_text,
        bg='black',
        fg='#E0E0E0',
        font=('Arial', 11),
        justify='left',
        wraplength=550
    )
    instructions_label.pack(fill='both', expand=True)
    
    # Close button
    close_button = RoundedButton(
        instructions_window,
        text='Close',
        width=150,
        height=45,
        radius=15,
        bg='#4CAF50',
        hover_bg="#99C59B",
        fg='white',
        font=('Arial', 12, 'bold'),
        command=instructions_window.destroy
    )
    close_button.pack(pady=(0, 20))

play_button = RoundedButton(
    middle_frame,
    text='Play',
    width=260,
    height=70,
    radius=25,
    bg='#4CAF50',
    hover_bg="#99C59B",
    fg='white',
    font=('Arial', 20, 'bold'),
    command=play_game
)
play_button.pack(pady=(20, 10))

how_to_play_button = RoundedButton(
    middle_frame,
    text='How to Play',
    width=260,
    height=55,
    radius=25,
    bg='#3B3F4A',
    hover_bg="#5C616E",
    fg='white',
    font=('Arial', 14),
    command=show_instructions
)
how_to_play_button.pack(pady=(0, 20))


tree.mainloop()
