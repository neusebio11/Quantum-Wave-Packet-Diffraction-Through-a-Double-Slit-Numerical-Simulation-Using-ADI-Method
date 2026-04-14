#!/usr/bin/env python3
"""
Standalone video generator for the quantum wave packet simulation.
Run from the project directory: python3 make_videos.py
"""
import os, subprocess, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from scipy.ndimage import zoom
from PIL import Image

N, L, FPS, DPI, GAMMA = 200, 60.0, 12, 100, 0.4
tmp = '/tmp/vid_frames'
os.makedirs(tmp, exist_ok=True)
os.makedirs('videos', exist_ok=True)

def load_frames(fd, shape=(N, N)):
    frames = []
    for f in sorted(os.listdir(fd)):
        if f.endswith('.png'):
            data = np.array(Image.open(os.path.join(fd, f)))[:, :, 0].astype(float)
            frames.append(zoom(data, (shape[0]/data.shape[0], shape[1]/data.shape[1]), order=1))
    if not frames:
        return []
    mx = max(m.max() for m in frames)
    return [m / mx for m in frames]

def make_video(frames, title, outfile):
    if not frames:
        return
    vmax = max(m.max() for m in frames)
    norm = mcolors.PowerNorm(gamma=GAMMA, vmin=0, vmax=vmax)
    n = len(frames)

    # Clean temp dir
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))

    # Render each frame
    for i in range(n):
        fig, ax = plt.subplots(figsize=(7, 5.5))
        im = ax.imshow(frames[i], cmap='inferno', norm=norm,
                        extent=[0, L, 0, L], origin='lower',
                        aspect='auto', interpolation='bilinear')
        ax.set_xlabel('x (a.u.)')
        ax.set_ylabel('y (a.u.)')
        ax.set_title(title + '  frame ' + str(i) + '/' + str(n-1))
        fig.colorbar(im, ax=ax, label='|psi|^2', shrink=0.8)
        fig.savefig(tmp + '/frame_' + str(i).zfill(4) + '.png', dpi=DPI, bbox_inches='tight')
        plt.close(fig)

    print(f'  Rendered {len(os.listdir(tmp))} PNGs')
    if not os.path.exists(tmp + '/frame_0000.png'):
        print('ERROR: no temp files!')
        return

    # Run ffmpeg as subprocess list (no shell escaping issues)
    cmd = [
        'ffmpeg', '-y',
        '-framerate', str(FPS),
        '-i', tmp + '/frame_%04d.png',
        '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2',
        '-c:v', 'libx264',
        '-pix_fmt', 'yuv420p',
        '-crf', '18',
        outfile,
    ]
    print('  Running ffmpeg...')
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f'  Return code: {r.returncode}')
    if r.returncode == 0:
        sz = os.path.getsize(outfile) // 1024
        print(f'SAVED: {outfile} ({sz} KB)')
    else:
        err = r.stderr + r.stdout
        print(f'ERROR:\n{err[-1200:]}')
        if os.path.exists(outfile):
            os.remove(outfile)

    # Cleanup
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))

print('Loading frames...')
fp = load_frames('frames/perp')
fo = load_frames('frames/oblique')
print(f'Perp: {len(fp)}, Oblique: {len(fo)}')

make_video(fp, 'Perpendicular (k0x=0)', 'videos/diffraction_perp.mp4')
make_video(fo, 'Oblique (theta=33.7 deg)', 'videos/diffraction_oblique.mp4')
print('Done!')
