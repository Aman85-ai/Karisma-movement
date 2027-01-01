#!/usr/bin/env python3
"""Tambah masa perkataan: python3 tambah.py <babak> <masa,masa,...>  (bilangan mesti sama dengan skrip dalam ../kata.json)"""
import json, sys
k = json.load(open('imran-kata.json')); a = json.load(open('../kata.json'))[sys.argv[1]]; t = [float(x) for x in sys.argv[2].split(',')]
assert len(t) == len(a) and t == sorted(t), (len(t), len(a))
k[sys.argv[1]] = [[w, x] for (w, _), x in zip(a, t)]
open('imran-kata.json', 'w').write("{" + ",\n".join(json.dumps(x) + ":" + json.dumps(v) for x, v in k.items()) + "}\n"); print(sorted(k))
