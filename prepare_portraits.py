from PIL import Image
from pathlib import Path

root = Path(__file__).resolve().parent
sheet = Image.open(root.parent / 'character-portraits.png')
edges = [5, 253, 502, 744, 989, 1242]
top = [180, 195, 260, 175, 225]
for i, name in enumerate(['student', 'worker', 'elder', 'police', 'scammer']):
    sheet.crop((edges[i] + 5, top[i], edges[i+1] - 5, top[i] + 500)).save(root / f'{name}.png')
