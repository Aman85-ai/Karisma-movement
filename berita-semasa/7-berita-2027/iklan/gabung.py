"""Campur bunyi kecil pada iklan dan sambung selepas video berita. Jalankan dari folder projek: python3 iklan/gabung.py"""
import subprocess, sys
sys.path.insert(0, 'alat'); import bunyi
bunyi.ACARA = [(0.05, lambda: bunyi.whoosh(.9, .6, 180, 800), -24), (5.72, bunyi.cap, -24)]
bunyi.utama('renders/iklan-v.mp4', 'renders/iklan-b.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'renders/b.mp4', '-i', 'renders/iklan-b.mp4', '-filter_complex',
  '[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a];[a]volume=-1.8dB[o]', '-map', '[v]', '-map', '[o]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '6M', '-bufsize', '12M',
  '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', 'hasil/7-berita-2027-imran-iklan.mp4'], check=True)
