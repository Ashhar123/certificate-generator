from PIL import Image, ImageDraw, ImageFont
import cv2
import csv
import os
temp = "template.png"
cv_img = cv2.imread(temp)
gray = cv2.cvtColor(cv_img, cv2.COLOR_BGR2GRAY)
_,thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)
cv2.imwrite("debug_thresh.png", thresh)
contours, _ = cv2.findContours(thresh, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
name = None
max_w = 0
os.makedirs("output", exist_ok=True)


for c in contours:
    x, y, w, h = cv2.boundingRect(c)
    if w>100 and h< 15:
        print(x, y, w, h)
        if w>max_w:
            max_w = w
            name = (x, y, w, h)
line_x, line_y, line_w, line_h = name
center_x = line_x + (line_w // 2)
with open("participants.csv", "r") as f:
    for row in csv.DictReader(f):
        person_name = row["name"]
        img = Image.open(temp)
        draw = ImageDraw.Draw(img)
        font_size = 80
        name_font = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", font_size)

        while draw.textlength(person_name, font=name_font) > (line_w - 60) and font_size > 20:
            font_size -= 4
            name_font = ImageFont.truetype("C:/Windows/Fonts/georgia.ttf", font_size)
        draw.text((center_x, line_y - 7), person_name, fill=(15, 38, 66), font=name_font, anchor="mb")
        img.save(f"output/{person_name}.png")
