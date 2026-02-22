import cv2
import numpy as np

def getLimits(color):
    c = np.uint8([[color]])
    hsvC=cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
    h = hsvC[0][0][0]
    lower = np.array([max(0, h-10), 100, 100],dtype=np.uint8)
    upper = np.array([min(179, h+10), 255, 255],dtype=np.uint8)
    return lower, upper

# test function
if __name__ == "__main__":
    # yellow color in BGR format
    color = [0, 255, 255]
    lower, upper = getLimits(color)
    print("Lower HSV:", lower)
    print("Upper HSV:", upper)