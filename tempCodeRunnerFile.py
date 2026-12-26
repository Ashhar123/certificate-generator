from PIL import Image, ImageDraw, ImageFont
import cv2
temp = "template.png"
cv_img = cv2.imread(temp)
gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
_,thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
cv2.imwrite("debug_thresh.png", thresh)
contours, _ = cv2.findContours(thresh, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
for c in contours:
    x, y, w, h = cv2.boundingRect(c)
    if w>100 and h< 15:
        print(x, y, w, h)


img = Image.open(temp)
draw = ImageDraw.Draw(img)
font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 50)
draw.text((200, 300), "ASH", fill="black", font=font)
draw.text((200, 380), "", fill="black", font=font)
print(img.mode)
print(img.size)
img.save("test_cert.png")
