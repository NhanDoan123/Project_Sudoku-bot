import dxcam
import cv2
import numpy as np

def Capture():
    base = cv2.imread('Corner.png')
    base_gray = cv2.cvtColor(base, cv2.COLOR_BGR2GRAY)

    camera = dxcam.create(output_idx=0, output_color= "BGR")
    screen_rect = (0,0,2560,1600)
    frame = camera.grab(region = screen_rect)

    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)

    result = cv2.matchTemplate(base_gray, gray, cv2.TM_CCOEFF_NORMED)
    _,_,_, max_loc = cv2.minMaxLoc(result)
    top_left = max_loc[0]+22,max_loc[1]+24
    bottom_right = (top_left[0] + 760, top_left[1] + 760)
    cv2.rectangle(frame, top_left, bottom_right, (0, 0, 255), 3)
    game_window = (top_left[0],top_left[1],bottom_right[0],bottom_right[1])
    frame = camera.grab(region = game_window)
    return frame


# print(max_val)
# cv2.imshow("",frame)
# cv2.waitKey(0)
# cv2.destroyAllWindows()