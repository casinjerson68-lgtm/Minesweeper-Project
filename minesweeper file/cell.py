from logging import root
from tkinter import Button, Label
import random
import settings
import ctypes
import sys

class Cell:
    all = []
    cell_count= settings.CELL_COUNT
    cell_count_label_object = None
    def __init__(self, x, y, is_mine=False):
        self.is_mine = is_mine
        self.is_opened = False
        self.is_mine_candidate = False
        self.cell_btn_object = None
        self.x = x
        self.y = y

        # Append the object to the Cell.all list
        Cell.all.append(self)

    def Create_btn_object(self, location):
        btn = Button(
            location,
            width=12,
            height=4,          
        )
        btn.bind('<Button-1>', self.left_click_actions) # Left Click
        btn.bind('<Button-3>', self.right_click_actions) # Right Click
        self.cell_btn_object = btn
      
    @staticmethod    
    def create_cell_count_label(location):
        lbl = Label(
            location,
            bg='black',
            fg='white',
            text=f"Cells Left:{Cell.cell_count}",
            width=12,
            height=4,
            font=("", 30)
        )
        Cell.cell_count_label_object = lbl

    def left_click_actions(self, event):
        if self.is_mine:
            self.show_mine()
        else:
            if self.surrounded_cell_mines_length == 0:
                for cell_obj in self.surrounded_cell:
                    cell_obj.show_cell()
            self.show_cell()
            # If Mines count is equal to the cells left count player won
            if Cell.cell_count == settings.MINES_COUNT:
                ctypes.windll.user32.MessageBoxW(0, "Congratulations!", "You won the game!", 0)
                sys.exit()
            
        # Cancel left and right click events if the cell is already opened
        self.cell_btn_object.unbind('<Button-1>')
        self.cell_btn_object.unbind('<Button-3>')


    def get_cell_by_axis(self, x, y):
        # Return a cell object based on the value of x and y
        for cell in Cell.all:
            if cell.x == x and cell.y == y:
                return cell
        return None

    @property
    def surrounded_cell(self):
        cells = [
            self.get_cell_by_axis(self.x - 1, self.y - 1),
            self.get_cell_by_axis(self.x - 1, self.y),
            self.get_cell_by_axis(self.x - 1, self.y + 1),
            self.get_cell_by_axis(self.x, self.y - 1),
            self.get_cell_by_axis(self.x, self.y + 1),
            self.get_cell_by_axis(self.x + 1, self.y - 1),
            self.get_cell_by_axis(self.x + 1, self.y),
            self.get_cell_by_axis(self.x + 1, self.y + 1),
        ]

        return [cell for cell in cells if cell is not None]

    @property
    def surrounded_cell_mines_length(self):
        counter = 0
        for cell in self.surrounded_cell:
            if cell.is_mine:
                counter += 1
        
        return counter

    def show_cell(self):
        if not self.is_opened:
            Cell.cell_count -= 1
            self.cell_btn_object.configure(text=self.surrounded_cell_mines_length)
            # Replace the text of cell count label with the newer count
            if Cell.cell_count_label_object:
                Cell.cell_count_label_object.configure(
                    text=f"Cells Left:{Cell.cell_count}"
            )
            # if this was a mine candidate, then for safety we should
            # configure the background color to SystemButtonFace
            self.cell_btn_object.configure(
                bg='SystemButtonFace'
            )
               
            # Mark the cell as opened (Use this as the last line of this method)
            self.is_opened = True
            

    def show_mine(self):

            # mark clicked mine instantly
            self.cell_btn_object.configure(bg="red", text="💣")

            # reveal all mines first (like Windows Minesweeper)
            self.reveal_all_mines()

            # delay before popup (gives "animation feel")
            self.cell_btn_object.after(600, self.game_over_popup)
        
    def reveal_all_mines(self):

        delay = 0

        for cell in Cell.all:

            if cell.is_mine:
                
                delay += 50

                cell.cell_btn_object.after(
                    delay,
                    lambda c=cell: c.cell_btn_object.configure(
                        bg="red",
                        text="💣"
                    )
                )

           
            
    def game_over_popup(self):

        retry = ctypes.windll.user32.MessageBoxW(
            0,
            "Play again?",
            "Game Over",
            4
        )

        if retry == 6:  # YES
           self.restart_game()

        else:
         sys.exit()
         
    def restart_game(self):
        
         # reset state first
        for cell in Cell.all:
            cell.is_mine = False
            cell.is_opened = False
            cell.is_mine_candidate = False

            cell.cell_btn_object.configure(
            text="",
            bg="SystemButtonFace"
        )

            # re-randomize mines AFTER reset
            Cell.randomize_mines()

            Cell.cell_count = settings.CELL_COUNT
            Cell.randomize_mines()

        for cell in Cell.all:

            cell.is_opened = False
            cell.is_mine_candidate = False

            cell.cell_btn_object.configure(
                text="",
                bg="SystemButtonFace"
            )

            cell.cell_btn_object.bind(
                "<Button-1>",
                cell.left_click_actions
            )

            cell.cell_btn_object.bind(
                "<Button-3>",
                cell.right_click_actions
            )

        if  Cell.cell_count_label_object:
            Cell.cell_count_label_object.configure(
                text=f"Cells Left:{Cell.cell_count}"
            )
            
            self.game_active = True
            
    def shake_effect(self):

        colors = ["red", "dark red", "red"]

        def shake(i=0):

            if i < len(colors):
               self.cell_btn_object.configure(bg=colors[i])
               self.cell_btn_object.after(80, lambda: shake(i + 1))

        shake()
              
    def right_click_actions(self, event):
       
        if not self.is_opened:

            if not self.is_mine_candidate:

                self.cell_btn_object.configure(
                text="🚩",
                fg="red"
                )
                self.is_mine_candidate = True

            else:

                self.cell_btn_object.configure(
                text="",
                fg="red"
                )
                self.is_mine_candidate = False
                

    @staticmethod
    def randomize_mines():
        # Reset mines
        for cell in Cell.all:
            cell.is_mine = False

        picked_cells = random.sample(Cell.all, settings.MINES_COUNT)
        for cell in picked_cells:
            cell.is_mine = True

    def __repr__(self):
        return f"cell({self.x},{self.y})"
