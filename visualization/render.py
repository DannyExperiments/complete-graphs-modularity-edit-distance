"""Regenerate edits.gif and the single-file offline explorer ZIP with Pillow."""
import json
import math
import re
import zipfile
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
HTML = (ROOT / 'explorer.html').read_bytes()
model = json.loads(re.search(rb'<script id="graph" type="application/json">(.*?)</script>', HTML).group(1))
labels = model['left'] + model['right']
removed = list(map(tuple, model['remove']))
assert len(labels) == 6 and len(set(removed)) == 4
PAPER, INK = '#f9f8f0', '#193f43'
TEAL, COPPER = '#196e63', '#995027'

def font(size, bold=False):
    names = ('Arial Bold.ttf', 'DejaVuSans-Bold.ttf') if bold else ('Arial.ttf', 'DejaVuSans.ttf')
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    raise RuntimeError('Use an installed Arial or DejaVu Sans font.')

def frame(k, phase):
    image = Image.new('RGB', (900, 470), PAPER)
    draw = ImageDraw.Draw(image)
    draw.text((30, 19), 'Four edits on a six-vertex complete graph', font=font(34, True), fill=INK)
    draw.text((32, 69), 'Keep both triangles. Remove only edges between them.', font=font(19), fill=INK)
    points = []
    yaw = .54 + .16 * math.sin(phase)
    for i in range(6):
        t = 2 * math.pi * (i % 3) / 3 + (0 if i < 3 else .38)
        x, y, z = -1.35 if i < 3 else 1.35, math.cos(t), math.sin(t)
        xx = x*math.cos(yaw) - z*math.sin(yaw)
        zz = x*math.sin(yaw) + z*math.cos(yaw)
        points.append((270+128*xx, 267-105*(y*math.cos(.29)-zz*math.sin(.29)), y*math.sin(.29)+zz*math.cos(.29)))
    a = b = c = 0
    edges = sorted(combinations(range(6), 2), key=lambda pair: (pair[0]<3)==(pair[1]<3))
    for i,j in edges:
        if (i,j) in removed[:k]:
            continue
        cross = i < 3 <= j
        if cross: c += 1
        elif i < 3: a += 1
        else: b += 1
        draw.line([points[i][:2], points[j][:2]], fill='#93a2a4' if cross else (TEAL if i<3 else COPPER), width=2 if cross else 5)
    for i in sorted(range(6), key=lambda v: points[v][2]):
        x,y,_ = points[i]
        draw.ellipse((x-14,y-14,x+14,y+14), fill=TEAL if i<3 else COPPER, outline=PAPER, width=2)
        draw.text((x,y),labels[i],anchor='mm',font=font(13,True),fill='white')
    assert (a,b,c) == (3,3,9-k)
    score = Fraction(4*a*b-c*c,2*(a+b+c)**2)
    draw.rounded_rectangle((506,121,868,386),radius=15,fill='#e9eee7')
    draw.text((531,141), f'{k} of 4 edges removed',font=font(23,True),fill=INK)
    draw.text((531,193), f'Internal edges     {a} and {b}',font=font(20),fill=INK)
    draw.text((531,228), f'Crossing edges   {c}',font=font(20),fill=INK)
    draw.line((531,269,843,269),fill='#b6c6bf',width=1)
    relation = '>' if k==4 else '=' if k==3 else '<'
    draw.text((531,281), f'4ab  {relation}  c²       36  {relation}  {c*c}',font=font(22,True),fill=INK)
    draw.text((531,333),'Partition score   '+str(score).replace('-','−'),font=font(20),fill=INK)
    notes = ['Nine edges cross the cut between the two triangles.',
             'Remove A1–B1. The six internal edges stay in place.',
             'Remove A2–B2. Seven edges still cross.',
             'Remove A3–B3. The score reaches zero.',
             'Remove A1–B2. This cut now has positive modularity.']
    draw.text((31,420),notes[k],font=font(21,True),fill=TEAL if k==4 else INK)
    return image

frames = [frame(k, 2*math.pi*(15*k+i)/75) for k in range(5) for i in range(15)]
durations = [90]*len(frames)
for k in range(5):
    durations[(k+1)*15-1] = 600 if k<3 else 1400
frames[0].save(ROOT/'edits.gif', save_all=True, append_images=frames[1:], loop=0, duration=durations, optimize=True)
with zipfile.ZipFile(ROOT/'explorer.zip','w') as archive:
    member = zipfile.ZipInfo('explorer.html', (2026,11,28,0,0,0))
    archive.writestr(member, HTML, compress_type=zipfile.ZIP_DEFLATED)
