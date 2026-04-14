#!/usr/bin/env python3
path = 'TPC2_NunoEusebio.ipynb'
with open(path, 'r') as f:
    lines = f.readlines()

# Line 1114 is broken. Replace it entirely.
# In the JSON file, each source line is a JSON string like:
#    "    cmd = 'ffmpeg...' \\\n",
#    "          '-vf ...' + outfile\n",
# The problem: line 1114 lost its opening "    " prefix and has unescaped quotes

# Build the replacement: a valid JSON string entry
replacement = '          "-vf scale=trunc(iw/2)*2:trunc(ih/2)*2 -c:v libx264 -pix_fmt yuv420p -crf 18 " + outfile\\n",\n'
# Wait - that still has unescaped double quotes inside a JSON string.
# In JSON, the line should be:
#    "          \"-vf scale=...\" + outfile\n",
# But we can't use double quotes inside the value without escaping.
# Better: just use single quotes in the Python source code:
replacement = "          ' -vf scale=trunc(iw/2)*2:trunc(ih/2)*2 -c:v libx264 -pix_fmt yuv420p -crf 18 ' + outfile\\n\",\n"

lines[1113] = replacement

with open(path, 'w') as f:
    f.writelines(lines)

import json
with open(path, 'r') as f:
    nb = json.load(f)

print('JSON valid!')
# Check the cell
for cell in nb['cells']:
    if cell.get('id') == 'cell-videos':
        for i, line in enumerate(cell['source']):
            if 'scale=' in line or 'ffmpeg' in line.lower():
                print(f'  Cell line {i}: {line.rstrip()[:80]}')
        break
