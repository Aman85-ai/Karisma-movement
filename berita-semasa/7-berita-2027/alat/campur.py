"""Campur kesan bunyi ikut masa.json. Guna: python3 alat/campur.py masuk.mp4 keluar.mp4"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bunyi
bunyi.ACARA = [(t, (lambda s=s: eval(s, vars(bunyi))), a) for t, s, a in json.load(open('masa.json'))['acara']]
bunyi.utama(sys.argv[1], sys.argv[2])
