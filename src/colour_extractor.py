import cv2
import numpy as np
import matplotlib
# 1. Define the callback function
def scale_lab(lab):
    lab[0] = lab[0] * 100 / 255  # Scale the L value to 0-255
    lab[1] = lab[1] - 128  # Shift the A value to -128 to 127
    lab[2] = lab[2] - 128  # Shift the B value to -128 to 127
    return lab

def draw_circle(event, x, y, flags, param):
    # Check if the left button was pressed down
    if event == cv2.EVENT_LBUTTONDOWN:
        #edge case
        x1, x2, y1, y2 = max(0, x - 10), min(img.shape[1], x + 10), max(0, y - 10), min(img.shape[0], y + 10)
        #Convert to 0-1 float range
        img_1 = img_rgb / 255.0
        hex_value = matplotlib.colors.rgb2hex(img_1[y, x])  # Print the HEX value of the pixel
        patch = img_lab[y1:y2, x1:x2]
        avg_patch = np.mean(patch, axis=(0, 1))
        lab = avg_patch.astype(np.float32)
        lab_r= scale_lab(lab)
        print(f"pixel LAB value: {lab_r}")  # Print the LAB value of the pixel
        print(f"pixel HEX value: {hex_value}")  # Print the HEX value of the pixel
        cv2.circle(img, (x, y), 20, (255, 0, 0), -1)

# 2. Setup the image and window
img = cv2.imread("C:\\Users\\ADMIN\\Downloads\\testerimage.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# Convert for processing (e.g., color segmentation)
img_lab = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2LAB)
cv2.namedWindow('WindowName')

# 3. Bind the callback function to the window
cv2.setMouseCallback('WindowName', draw_circle)

while True:
    cv2.imshow('WindowName', img)
    if cv2.waitKey(20) & 0xFF == 27: # Press 'ESC' to exit
        break

cv2.destroyAllWindows()
