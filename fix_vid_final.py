#!/usr/bin/env python3
"""Insert video generation cell - final working version."""
import json

path = 'TPC2_NunoEusebio.ipynb'

with open(path, 'r') as f:
    nb = json.load(f)

src = [
    '# ═══════════════════════════════════════════════════════════════════\n',
    '# Video Generation — Perpendicular & Oblique Incidence Animations\n',
    '# ═══════════════════════════════════════════════════════════════════\n',
    '\n',
    'import os, subprocess, numpy as np, matplotlib\n',
    "matplotlib.use('Agg')\n",
    'import matplotlib.pyplot as plt\n',
    'import matplotlib.colors as mcolors\n',
    'from scipy.ndimage import zoom\n',
    '\n',
    'N, L, FPS, DPI, GAMMA = 200, 60.0, 12, 100, 0.4\n',
    "tmp = '/tmp/vid_frames'\n",
    "os.makedirs(tmp, exist_ok=True)\n",
    "os.makedirs('videos', exist_ok=True)\n",
    '\n',
    'def load_frames(fd, shape=(N, N)):\n',
    '    from PIL import Image\n',
    '    frames = []\n',
    "    for f in sorted(os.listdir(fd)):\n",
    "        if f.endswith('.png'):\n",
    '            data = np.array(Image.open(os.path.join(fd, f)))[:, :, 0].astype(float)\n',
    '            frames.append(zoom(data, (shape[0]/data.shape[0], shape[1]/data.shape[1]), order=1))\n',
    '    if not frames: return []\n',
    '    mx = max(m.max() for m in frames)\n',
    '    return [m / mx for m in frames]\n',
    '\n',
    'def make_video(frames, title, outfile):\n',
    '    if not frames: return\n',
    '    vmax = max(m.max() for m in frames)\n',
    '    norm = mcolors.PowerNorm(gamma=GAMMA, vmin=0, vmax=vmax)\n',
    '    n = len(frames)\n',
    '\n',
    "    for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))\n",
    '    for i in range(n):\n',
    '        fig, ax = plt.subplots(figsize=(7, 5.5))\n',
    "        im = ax.imshow(frames[i], cmap='inferno', norm=norm,\n",
    "                        extent=[0, L, 0, L], origin='lower',\n",
    "                        aspect='auto', interpolation='bilinear')\n",
    "        ax.set_xlabel('x (a.u.)')\n",
    "        ax.set_ylabel('y (a.u.)')\n",
    "        ax.set_title(title + '  frame ' + str(i) + '/' + str(n-1))\n",
    "        fig.colorbar(im, ax=ax, label='|psi|^2', shrink=0.8)\n",
    "        fig.savefig(tmp + '/frame_' + str(i).zfill(4) + '.png', dpi=DPI, bbox_inches='tight')\n",
    '        plt.close(fig)\n',
    '\n',
    "    print(f'  Temp files: {len(os.listdir(tmp))} PNGs')\n",
    "    if not os.path.exists(tmp + '/frame_0000.png'):\n",
    "        print('ERROR: no temp files!')\n",
    "        return\n",
    '\n',
    '    # Build ffmpeg command as LIST (no shell=True, no escaping issues)\n',
    '    cmd = [\n',
    "        'ffmpeg', '-y',\n",
    "        '-framerate', str(FPS),\n",
    "        '-i', tmp + '/frame_%04d.png',\n",
    "        '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2',\n",
    "        '-c:v', 'libx264',\n",
    "        '-pix_fmt', 'yuv420p',\n",
    "        '-crf', '18',\n",
    "        outfile,\n",
    '    ]\n',
    "    print(f'  Running ffmpeg...')\n",
    "    r = subprocess.run(cmd, capture_output=True, text=True)\n",
    "    print(f'  Return code: {r.returncode}')\n",
    '    if r.returncode == 0:\n',
    "        sz = os.path.getsize(outfile) // 1024\n",
    "        print(f'SAVED: {outfile} ({sz} KB)')\n",
    '    else:\n',
    "        err = r.stderr + r.stdout\n",
    "        print(f'ERROR:\\n{err[-1200:]}')\n",
    "        if os.path.exists(outfile):\n",
    "            os.remove(outfile)\n",
    '\n',
    "    for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))\n",
    '\n',
    "# ── Run ─────────────────────────────────────────────────────────────\n",
    "fp = load_frames('frames/perp')\n",
    "fo = load_frames('frames/oblique')\n",
    "print(f'Perp: {len(fp)}, Oblique: {len(fo)}')\n",
    '\n',
    "make_video(fp, 'Perpendicular (k0x=0)', 'videos/diffraction_perp.mp4')\n",
    "make_video(fo, 'Oblique (theta=33.7 deg)', 'videos/diffraction_oblique.mp4')\n",
    "print('Done!')\n",
]

for cell in nb['cells']:
    if cell.get('id') == 'cell-videos':
        cell['source'] = src
        break

with open(path, 'w') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

code = ''.join(src)
compile(code, '<cell>', 'exec')
print('Valid Python, lines:', len(src))
print('Key: ffmpeg cmd as list (shell=False), scale filter for even dimensions')
