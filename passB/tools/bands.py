#!/usr/bin/env python3
"""Layout-only helper: find text-line bands on each page by row ink projection and report band heights.
Large root type gives taller bands. No character recognition. Usage: bands.py FIRST LAST"""
import sys
import numpy as np
from PIL import Image
for p in range(int(sys.argv[1]), int(sys.argv[2])+1):
    im=np.array(Image.open(f'passB/pages/p-{p:03d}.png').convert('L').reduce(2)).astype(float)
    H,W=im.shape
    ink=(im<110)[:, int(W*0.08):int(W*0.92)]
    rows=ink.sum(1)
    on=rows>W*0.004
    bands=[];s=None
    for y,v in enumerate(on):
        if v and s is None: s=y
        if not v and s is not None:
            if y-s>8: bands.append((s,y,int(ink[s:y].any(0).argmax())))
            s=None
    big=[(round(a/H,3),b-a,x) for a,b,x in bands if b-a>=int(sys.argv[3]) ] if len(sys.argv)>3 else [(round(a/H,3),b-a,x) for a,b,x in bands]
    print(p, big)
