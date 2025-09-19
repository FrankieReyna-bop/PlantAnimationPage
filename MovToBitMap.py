import cv2
import os
import shutil

from PIL import Image
import glob

cap = cv2.VideoCapture("MAMALove.mov")
shutil.rmtree("frames")
os.makedirs("frames", exist_ok=True)

i = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.resize(frame, (128, 64))
    
    frame = cv2.bitwise_not(frame)
    thresh, frame = cv2.threshold(frame, 0, 255, cv2.THRESH_BINARY)
    cv2.imwrite(f"frames/frame_{i:04d}.bmp", frame)  # saves as BMP
    i += 1
cap.release()

frame_files = sorted(glob.glob("frames/*.bmp"))
with open("animation.bin", "wb") as out:
    for fname in frame_files:
        img = Image.open(fname).convert("1")
        out.write(img.tobytes())
