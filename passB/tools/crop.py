#!/usr/bin/env python3
"""Crop a horizontal band of a rendered page (360 dpi) for reading/keeping.
Usage: python3 passB/tools/crop.py PAGE Y0 Y1 NAME [X0 X1]  (fractions of page height/width)
Writes passB/crops/pNNN_NAME.png"""
import sys
from PIL import Image
p=int(sys.argv[1]); y0=float(sys.argv[2]); y1=float(sys.argv[3]); name=sys.argv[4]
x0=float(sys.argv[5]) if len(sys.argv)>5 else 0.0; x1=float(sys.argv[6]) if len(sys.argv)>6 else 1.0
im=Image.open(f'passB/pages/p-{p:03d}.png'); W,H=im.size
c=im.crop((int(x0*W),int(y0*H),int(x1*W),int(y1*H)))
out=f'passB/crops/p{p:03d}_{name}.png'; c.save(out, optimize=True); print(out, c.size)
