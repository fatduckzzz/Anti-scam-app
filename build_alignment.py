"""Draw a diagnostic tile map from the exact coordinates used by the game."""
import json
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
result = subprocess.run(
    ['node', '-e', "global.window=global;require('./winding-route.js');console.log(JSON.stringify(CITY_ROUTE))"],
    cwd=root, capture_output=True, text=True, check=True
)
route = json.loads(result.stdout)
image = Image.open(root / 'city-winding-connected.png').convert('RGBA').resize((940, 1029))
overlay = Image.new('RGBA', image.size)
draw = ImageDraw.Draw(overlay)
font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 16)
for points, color in [
    (route['before'] + route['long'] + route['after'], (255, 0, 185, 255)),
    (route['short'], (23, 210, 130, 255))
]:
    for i, (x, y) in enumerate(points, 1):
        draw.rounded_rectangle((x-22, y-19, x+22, y+19), radius=9, fill=(255, 255, 255, 65), outline=color, width=4)
        draw.text((x, y), str(i), anchor='mm', font=font, fill='#15354a')
Image.alpha_composite(image, overlay).convert('RGB').save(root / 'alignment-guide.png')
