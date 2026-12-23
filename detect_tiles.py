"""Detect cream tile interiors and match the existing route to their centroids."""
import json
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

root = Path(__file__).resolve().parent
result = subprocess.run(['node', '-e', "global.window=global;require('./route.js');console.log(JSON.stringify(CITY_ROUTE))"], cwd=root, capture_output=True, text=True, check=True)
route = json.loads(result.stdout)
rgb = np.asarray(Image.open(root / 'city.png').convert('RGB')).astype(np.int16)
r, g, b = rgb.transpose(2, 0, 1)
mask = (r > 239) & (g > 210) & (g < 248) & (b > 175) & (b < 226) & (r-g > 8) & (g-b > 14)
labels, _ = ndimage.label(mask)
sizes = np.bincount(labels.ravel())
ids = np.flatnonzero((sizes > 900) & (sizes < 10000))
centers = np.array([(x, y) for y, x in ndimage.center_of_mass(mask, labels, ids)])
used = set()
result_route = {}
for part in ('before', 'long', 'short', 'after'):
    selected = []
    for x, y in route[part]:
        distances = np.sum((centers - [x, y]) ** 2, axis=1)
        candidates = np.argsort(distances)
        for index in candidates:
            index = int(index)
            if distances[index] > 55**2:
                break
            if index not in used:
                used.add(index)
                selected.append([round(float(v)) for v in centers[index]])
                break
    result_route[part] = selected
output = '// Automatically detected tile centers from city.png.\nwindow.CITY_ROUTE = ' + json.dumps(result_route, ensure_ascii=False, indent=2) + ';\n'
(root / 'detected-route.js').write_text(output, encoding='utf-8')
print({key: len(value) for key, value in result_route.items()})
