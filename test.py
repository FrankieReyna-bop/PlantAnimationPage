from PIL import Image
import matplotlib.pyplot as plt

# img = Image.open("frames/frame_0005.bmp").convert("1").resize((128,64))
# img.show()  # see how it looks before writing to .bin

# Parameters for your OLED
WIDTH = 128
HEIGHT = 64
FRAME_SIZE = WIDTH * HEIGHT // 8  # 1024 bytes for 128x64 1-bit

# Open your binary file
with open("animation.bin", "rb") as f:
    f.seek(5 * FRAME_SIZE)
    data = f.read(FRAME_SIZE)  # read only the first frame

# Convert 1-bit bytes to pixels
pixels = []
for byte in data:
    for bit in range(7, -1, -1):   # MSB first
        pixels.append(1 - ((byte >> bit) & 1))  # invert black/white

pixels = pixels[:WIDTH*HEIGHT]

img = Image.new('1', (WIDTH, HEIGHT))
img.putdata(pixels)
plt.imshow(img, cmap='gray')
plt.show()
