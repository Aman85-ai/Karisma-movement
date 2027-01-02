"""Susun bingkai dalam satu lembaran. Guna: python3 alat/lembaran.py <folder> <keluar.jpg> [lajur] [lebar]"""
import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'/*.jpg'));c=int(sys.argv[3]) if len(sys.argv)>3 else 6;w=int(sys.argv[4]) if len(sys.argv)>4 else 330;h=w*16//9
W=Image.new('RGB',(c*w,-(-len(f)//c)*h))
for i,x in enumerate(f): W.paste(Image.open(x).resize((w-4,h-4)),((i%c)*w,(i//c)*h))
W.save(sys.argv[2],quality=88)
