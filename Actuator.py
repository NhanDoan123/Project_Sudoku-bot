from pynput.mouse import Button,Controller as MouseController
from pynput.keyboard import Controller as KeyboardController
import time

mouse = MouseController()
keyboard = KeyboardController()

def fill_in(grid):
    for i in range(9):
        for j in range(9):
            mouse.position = (300+j*85,550+i*85)
            mouse.click(Button.left,1)
            keyboard.type(str(grid[i][j]))
            time.sleep(0.01)
