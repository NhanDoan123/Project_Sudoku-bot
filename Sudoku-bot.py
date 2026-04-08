import pytesseract
import cv2
import cv2
import numpy as np
from Solver import is_valid, solve
from Live import Capture
from Actuator import fill_in


def check_blank(cell_img):
    gray = cv2.cvtColor(cell_img,cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (3,3), 0)
    std_dev = np.std(blurred)
    if std_dev < 15:
        return True
    else:
        return False


# --- Load image ---
img = Capture()

h, w = img.shape[:2]

rows, cols = 9, 9

x_coords = np.linspace(0, w, cols + 1, dtype=int)
y_coords = np.linspace(0, h, rows + 1, dtype=int)

cells = []
blank = np.zeros((rows,cols),dtype=bool)
grid = np.zeros((rows,cols),dtype=int)

for i in range(rows):
    row_cells = []
    for j in range(cols):
        y1, y2 = y_coords[i], y_coords[i+1]
        x1, x2 = x_coords[j], x_coords[j+1]
        cell = img[y1:y2, x1:x2]
        h,w = cell.shape[:2]
        margin = int(min(h,w)*0.1)
        cell = cell[margin:h-margin, margin:w-margin]
        row_cells.append(cell)
    cells.append(row_cells)


# --- Check for blank cell ---
for i in range (rows):
    for j in range(cols):
        blank[i][j] = check_blank(cells[i][j])

# --- Read the number ---
for i in range(rows):
    for j in range(cols):
        if blank[i][j]:
            grid[i][j] = 100
        if not blank[i][j]:
            text = pytesseract.image_to_string(cells[i][j], config="--psm 10 -c tessedit_char_whitelist=123456789").strip()
            if text.isdigit(): 
                grid[i][j] = int(text)

for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 0:
            grid[i][j] = 9
for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 100:
            grid[i][j] = 0

# print(grid)
solve(grid)
print(grid)
fill_in(grid)
# cv2.imshow("",img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()



