#!/usr/bin/env python3
"""Jana index.html (satu video berterusan atas atlas kertas). Masa = saat dalam fail suara; OF ditambah untuk masa video."""
import json, math, random, html
OF=.15; D=92.6
S=dict(buka=0,uk=7.84,ca=17.2,lm=25.2,ua=33.68,ka=42.64,cu=52.31,ir=63.2,my=70.72,tu=84.86)
T=lambda x: round(x+OF,3)
# ---------- kapsyen: (mula, perkataan); '|' = baris baru ----------
K="""0.15 Tujuh;0.4 perkembangan|;0.96 penting
1.44 sedang;1.76 diperkatakan|;2.48 dunia;2.96 awal;3.2 tahun;3.52 ini
4.16 Dan;4.28 di;4.4 hujungnya,|;5.28 satu;5.68 yang;5.96 paling
6.4 dekat;6.8 dengan;7.0 kita
7.84 Di;8.0 UK,|;8.72 mulai;9.04 1;9.36 Januari
10.12 menjual;10.56 rokok|;10.88 kepada;11.24 sesiapa;11.68 yang
11.84 lahir;12.24 pada;12.48 2009|;13.52 atau;13.76 selepas
14.24 menjadi;14.64 kesalahan!
15.48 Larangan;15.96 ini;16.24 kekal!
17.2 Amerika;17.56 Syarikat|;18.0 menaikkan;18.56 tarif
18.8 kereta;19.12 Kanada|;19.6 daripada;20.04 25%
20.72 kepada|;21.2 35;21.84 peratus!
22.72 Tarikh;22.92 kuat;23.12 kuasanya|;23.88 belum!;24.08 diumumkan!
25.2 Di;25.32 Laut;25.64 Merah,|;26.13 gabungan;26.53 diketuai
27.0 Arab;27.28 Saudi;27.6 berkata|;28.24 26!;28.96 periuk;29.32 api;29.48 laut
29.84 telah;30.08 dialihkan
31.04 Angka;31.28 ini;31.64 belum!|;31.84 disahkan!;32.48 secara;32.76 bebas
33.68 Rusia;34.08 dan;34.24 Ukraine|;34.76 bersetuju
35.28 gencatan;35.76 senjata|;36.28 48!;37.04 jam!
37.36 sempena|;37.72 Tahun;38.0 Baru
38.64 Namun;39.0 kedua-dua;39.44 pihak|;39.88 saling;40.24 menuduh
40.64 melakukan;41.24 ribuan|;41.6 pelanggaran
42.64 Di;42.76 Kashmir,|;43.6 runtuhan;44.08 salji
44.48 meragut|;44.88 sekurang-kurangnya
45.76 72;46.48 nyawa
47.28 Setakat;47.6 1;47.84 Januari,|;48.64 10;48.96 orang;49.28 masih;49.64 hilang
50.16 dan;50.36 operasi;50.68 mencari|;51.16 diteruskan
52.31 Amerika;52.6 Syarikat|;53.04 menyerang
53.52 limbungan;53.92 tentera|;54.24 laut;54.52 di;54.64 Havana
55.12 Cuba,;55.56 pada|;55.84 28;56.4 Disember
57.24 Ia;57.41 dilaporkan!|;58.0 tindakan;58.48 ketenteraan
59.12 paling!;59.6 langsung!|;59.92 terhadap;60.32 Cuba
60.72 sejak;61.04 1961!
63.2 Letupan;63.64 dilaporkan!|;64.24 di;64.4 selatan;64.8 Iran
65.44 Amerika;65.84 dan;66.0 Iran|;66.32 menafikan!
66.96 berlaku;67.36 sebarang|;67.76 serangan
68.4 Puncanya;69.16 masih|;69.56 belum!;69.8 disahkan!
70.72 Di;70.88 Malaysia,|;71.72 Akta;72.0 Jenayah;72.4 Siber;72.8 2026
73.92 kini;74.28 berkuat;74.6 kuasa
75.28 Menyebarkan;75.92 deepfake|;76.53 dengan;76.72 niat!
77.04 melakukan;77.68 atau|;77.89 membantu;78.4 jenayah
78.96 boleh;79.36 didenda|;79.8 sehingga;80.16 RM500,000!
81.56 penjara;82.0 hingga|;82.32 7!;82.64 tahun!
83.28 atau;83.52 kedua-duanya
84.86 Antara;85.12 7;85.44 berita;85.92 ini,
86.44 mana;86.6 satu;86.96 paling|;87.28 memberi;87.56 kesan
87.92 pada;88.2 tahun;88.44 ini?
88.96 Tulis;89.2 nombor;89.48 pilihan|;89.84 anda;90.12 di;90.24 komen"""
baris=[]
for l in K.split('\n'):
    w=[]
    for x in l.split(';'):
        t,k=x.split(' ',1); br=k.endswith('|'); k=k.rstrip('|'); m=k.endswith('!'); w.append((float(t),k.rstrip('!'),m,br))
    baris.append(w)
kap=''
for i,w in enumerate(baris):
    a=T(w[0][0]); b=T(baris[i+1][0][0]) if i+1<len(baris) else D
    if b-a>4.2: b=a+4.2
    isi=''.join(f'<span data-t="{T(t)}"{" class=m" if m else ""}>{html.escape(k)}</span>'+('<br />' if br else '') for t,k,m,br in w)
    kap+=f'        <div class="ayat" id="k{i+1}" data-m="{a}" data-h="{round(b,3)}"><p>{isi}</p></div>\n'
# ---------- babak ----------
B=[ # id, nombor, nama, tarikh, [baris kad], label, sumber, masa label
 ('uk','7','UNITED KINGDOM','1 JANUARI 2027',['LAHIR 2009 KE ATAS:','<em>TIDAK BOLEH DIJUAL ROKOK</em>'],'LARANGAN KEKAL','SCMP/AFP, NHS',11.84,15.48),
 ('ca','6','KANADA','31 DISEMBER 2026',['<b id="tarif">25%</b><i class="pan" id="pan">➜</i><em id="tarif2">25%</em>'],'TARIKH KUAT KUASA BELUM DIUMUMKAN','The Irish Times',18.56,22.72),
 ('lm','5','LAUT MERAH','31 DISEMBER 2026',['<b id="periuk">26</b> <em>DIALIHKAN</em>'],'DAKWAAN GABUNGAN · BELUM DISAHKAN','The Defense Post',28.24,31.04),
 ('ua','4','UKRAINE - RUSIA','1 JANUARI 2027',['GENCATAN <em>48 JAM</em>'],'DUA-DUA PIHAK SALING MENUDUH','CBS News',35.28,39.88),
 ('ka','3','KASHMIR','SETAKAT 1 JANUARI 2027',['72 TERKORBAN'],'10 MASIH HILANG','France 24/AFP',45.76,48.64),
 ('cu','2','CUBA','28 DISEMBER 2026',['PALING LANGSUNG','<em>SEJAK 1961</em>'],'DILAPORKAN','Al Jazeera',58.48,57.41),
 ('ir','1','IRAN','1 JANUARI 2027',['PUNCA','<em>BELUM DISAHKAN</em>'],'LAPORAN AWAL','NV, Times of Israel',63.64,63.64),
 ('my','MY','MALAYSIA','1 JANUARI 2027',['DENDA HINGGA','<em>RM500,000</em>'],'PENJARA HINGGA 7 TAHUN','Bernama/MKN, SAYS',79.36,81.56)]
urut=list(S); akhir=lambda s: S[urut[urut.index(s)+1]]
hud=kad=''; js=[]
for n,(s,no,nama,tar,isi,lab,sum_,tk,tl_) in enumerate(B):
    a=round(T(S[s])-.1,3); b=round(T(akhir(s))-.1,3); d=round(b-a,3)
    bar=''.join(f'<i class="{"kini" if k==n else "sudah" if k<n else "belum"}" id="bar-{s}-{7-k}">{7-k}</i>' for k in range(7))
    hud+=f'''      <div id="hud-{s}" class="clip lapis hud" data-start="{a}" data-duration="{d}" data-track-index="3"><div class="hud-isi" id="hi-{s}">
        <div class="no tebal" id="no-{s}">{no}</div><div class="nm"><div class="nama tebal" id="nama-{s}">{nama}</div><div class="tarikh" id="tar-{s}">{tar}</div></div>
        <div class="bar" id="bar-{s}">{bar}</div></div></div>
'''
    ka=T(min(tk,tl_))-.12; kd=round(b-ka,3)
    kad+=f'''      <div id="kad-{s}" class="clip lapis kadl" data-start="{round(ka,3)}" data-duration="{kd}" data-track-index="4"><div class="kad" id="ki-{s}">
        <div class="isi tebal" id="isi-{s}">{''.join(f'<div>{x}</div>' for x in isi)}</div><div class="label" id="lab-{s}">{lab}</div><div class="sumber" id="sum-{s}">Sumber: {sum_}</div></div></div>
'''
    js.append(f'babak("{s}",{a},{b},{ka:.3f},{T(tk):.3f},{T(tl_):.3f});')
def pin(i,di,m,h,isi,extra='',cls=''): return f'      <div id="{i}" class="pin {cls}" data-di="{json.dumps(di)}" data-m="{T(m)}" data-h="{T(h)}" {extra}><div class="tegak" id="{i}-t">{isi}</div></div>\n'
def svg(w,h,d): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{d}</svg>'
N='#16324f';M='#b5482f';C='#fbf4e2'
rokok=svg(230,270,f'<rect x="20" y="70" width="190" height="190" rx="8" fill="{C}"/><rect x="20" y="70" width="190" height="62" fill="{M}"/>'+''.join(f'<rect x="{38+i*32}" y="{22+(i%2)*12}" width="26" height="60" fill="#fff" stroke="#d9c9a8" stroke-width="2"/><rect x="{38+i*32}" y="{22+(i%2)*12}" width="26" height="20" fill="#d99a4e"/>' for i in range(5))+f'<rect x="20" y="82" width="190" height="50" fill="{M}"/><text x="115" y="218" text-anchor="middle" font-family="Archivo Black" font-size="58" fill="{N}">2009</text><text x="115" y="168" text-anchor="middle" font-family="Montserrat" font-weight="700" font-size="28" fill="{N}">LAHIR</text>')
larang=svg(150,150,f'<circle cx="75" cy="75" r="58" fill="none" stroke="{C}" stroke-width="30"/><path d="M36 36L114 114" stroke="{C}" stroke-width="30"/><circle cx="75" cy="75" r="58" fill="none" stroke="{M}" stroke-width="18"/><path d="M36 36L114 114" stroke="{M}" stroke-width="18"/>')
kereta=svg(210,120,f'<path d="M12 84V62q0-10 12-13l34-6 26-28q6-6 15-6h48q9 0 14 7l20 28 14 4q9 3 9 12v24z" fill="{N}" stroke="{C}" stroke-width="7" stroke-linejoin="round"/><path d="M76 42l20-20h20v20zM124 42V22h22l14 20z" fill="#a9d6d2"/><circle cx="56" cy="86" r="20" fill="{C}"/><circle cx="56" cy="86" r="13" fill="#2b2b2b"/><circle cx="156" cy="86" r="20" fill="{C}"/><circle cx="156" cy="86" r="13" fill="#2b2b2b"/>')
kapal=svg(220,140,f'<path d="M10 84h200l-24 44H36z" fill="{M}" stroke="{C}" stroke-width="7" stroke-linejoin="round"/><path d="M40 54h34v28H40zM78 54h34v28H78zM78 24h34v28H78z" fill="#d99a4e" stroke="{C}" stroke-width="4"/><path d="M132 22h42v60h-42z" fill="{C}" stroke="#d9c9a8" stroke-width="3"/><path d="M140 32h26v12h-26z" fill="{N}"/>')
jam=svg(210,210,f'<circle cx="105" cy="105" r="98" fill="{C}"/><circle cx="105" cy="105" r="84" fill="#fff" stroke="{N}" stroke-width="12"/>'+''.join(f'<path d="M105 32V44" stroke="{N}" stroke-width="7" transform="rotate({i*30} 105 105)"/>' for i in range(12))+f'<path id="jarum" d="M105 110V48" stroke="{M}" stroke-width="10" stroke-linecap="round"/><path d="M105 108L140 124" stroke="{N}" stroke-width="11" stroke-linecap="round"/><circle cx="105" cy="105" r="10" fill="{N}"/>')
def buih(w,f): return svg(150,140,f'<path d="M20 10h110q12 0 12 12v62q0 12-12 12H{100 if f else 66}l{24 if f else -24} 34{'-30' if f else ' 0'}-34H20q-12 0-12-12V22q0-12 12-12z" fill="{w}" stroke="{C}" stroke-width="7" stroke-linejoin="round"/><path d="M44 42h62M44 64h40" stroke="{C}" stroke-width="9" stroke-linecap="round"/>')
gunung=svg(420,240,f'<path d="M10 230L120 70l60 84 70-128 160 204z" fill="#8fa9b5" stroke="{C}" stroke-width="8" stroke-linejoin="round"/><path d="M120 70l-38 56 24-8 16 18 18-20 14 2zM250 26l-46 84 26-10 20 22 22-26 26 14z" fill="#fff"/><path d="M200 230l50-204 160 204z" fill="#16324f" opacity=".14"/>')
garis_masa=svg(440,110,f'<rect x="4" y="4" width="432" height="102" rx="12" fill="{C}"/><path d="M50 40H390" stroke="#d9c9a8" stroke-width="10" stroke-linecap="round"/><path id="gm" d="M50 40H390" stroke="{M}" stroke-width="10" stroke-linecap="round" stroke-dasharray="340" stroke-dashoffset="340"/><circle cx="50" cy="40" r="14" fill="{N}"/><circle cx="390" cy="40" r="14" fill="{M}"/><text x="18" y="90" font-family="Archivo Black" font-size="32" fill="{N}">1961</text><text x="340" y="90" font-family="Archivo Black" font-size="32" fill="{M}">2026</text>')
jangkar=svg(120,150,f'<path d="M60 4C28 4 6 28 6 58c0 36 54 88 54 88s54-52 54-88C114 28 92 4 60 4z" fill="{N}" stroke="{C}" stroke-width="7"/><path d="M60 42v56M42 54h36M32 76q4 24 28 24t28-24" stroke="{C}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="60" cy="34" r="8" fill="none" stroke="{C}" stroke-width="6"/>')
tanya=svg(170,190,f'<path d="M14 10h142v140H100l-16 34-14-34H14z" fill="{C}" stroke="#d9c9a8" stroke-width="3"/><text x="85" y="122" text-anchor="middle" font-family="Archivo Black" font-size="120" fill="{M}">?</text>')
akta=svg(260,310,f'<path d="M10 10h190l50 50v240H10z" fill="{C}" stroke="#d9c9a8" stroke-width="3"/><path d="M200 10v50h50z" fill="#d9c9a8"/><text x="34" y="88" font-family="Montserrat" font-weight="700" font-size="38" fill="{N}">AKTA</text><text x="32" y="158" font-family="Archivo Black" font-size="66" fill="{N}">889</text><path d="M34 190H226M34 218H226M34 246H150" stroke="#a9b4bd" stroke-width="9" stroke-linecap="round"/>')
cop='<div class="cop tebal" id="cop">BERKUAT KUASA</div>'
pins=(pin('p-uk',[2.9,51.5],9.6,17.0,rokok)+pin('p-uk2',[5.9,53.6],14.24,17.0,larang)
 +pin('p-ca',[-97.5,53.5],17.9,24.9,kereta,'data-ke="[-96.5,40]" data-g="[19.1,2.6]"')
 +pin('l-ca',[-116,54.5],17.6,24.9,'<b>KANADA</b>',cls='lbl')+pin('l-us',[-119,38.8],17.3,24.9,'<b>AMERIKA SYARIKAT</b>',cls='lbl')
 +pin('p-lm',[45.6,12.0],26.2,33.4,kapal,'data-ke="[36.3,24.6]" data-g="[30.0,3.3]"')+pin('l-lm',[46,22.3],26.5,33.4,'<b>ARAB SAUDI</b>',cls='lbl putih')
 +pin('p-ua',[21.5,49.3],35.1,42.3,jam)+pin('p-b1',[30.2,50.2],39.7,42.3,buih(N,0))+pin('p-b2',[43.4,51.2],40.0,42.3,buih(N,1))
 +pin('l-ua',[31.2,48.0],33.9,42.3,'<b>UKRAINE</b>',cls='lbl putih')+pin('l-ru',[46.6,49.6],33.7,42.3,'<b>RUSIA</b>',cls='lbl putih')
 +pin('p-ka',[74.9,34.9],43.4,52.0,gunung)+pin('l-ka',[74.9,33.35],43.0,52.0,'<b>LEMBAH GUREZ</b>',cls='lbl')
 +pin('p-cu',[-82.35,23.1],54.3,62.9,jangkar)+pin('l-cu',[-85.4,23.6],54.64,62.9,'<b>HAVANA</b>',cls='lbl')+pin('p-gm',[-78.9,19.2],60.5,62.9,garis_masa)
 +pin('p-ir',[55.2,28.9],63.9,70.4,tanya)+pin('l-ir',[60.3,32.6],64.6,70.4,'<b>IRAN</b>',cls='lbl putih')
 +pin('p-my',[108.4,3.2],71.6,84.5,akta+cop)
 +''.join(pin(f'n{i}',c,.35+i*.11,7.5,f'<div class="bulat tebal">{7-i}</div>') for i,c in enumerate([[-3,54],[-100,56],[38,20],[33,49],[75,34.5],[-79,22],[54,31]]))
 +pin('n-my',[109,4],5.3,7.6,'<div class="bulat my tebal">MY</div>'))
random.seed(5)
lmerah=[(43.1,12.9),(42.4,14.3),(41.6,15.8),(40.6,17.3),(39.6,18.9)]
titik=[]
for i in range(26):
    u=i/25*(len(lmerah)-1); a=lmerah[int(min(u,3))]; b=lmerah[int(min(u,3))+1]; f=u-int(min(u,3))
    titik.append([round(a[0]+(b[0]-a[0])*f+random.uniform(-.75,.75)*(.35 if u<.6 else 1),2),round(a[1]+(b[1]-a[1])*f+random.uniform(-.3,.3),2)])
f=.55 # kamera bergerak sebelum ayat bermula
kam=lambda s,d,lon,lat,k: dict(t=round(T(S[s])-f,3),d=d,lon=lon,lat=lat,k=k)
cfg=dict(kamera=[dict(t=0,lon=18,lat=27,k=.205),dict(t=T(5.0),d=1.5,lon=106,lat=6,k=.62),
 kam('uk',1.7,-1.6,54.1,2.2),kam('ca',1.8,-97,49,.62),kam('lm',1.8,39.6,19.0,1.95),kam('ua',1.5,36.2,51.2,1.55),kam('ka',1.5,75,36.1,3.0),
 kam('cu',1.9,-79.8,24.4,2.5),kam('ir',1.9,54,33.0,1.75),kam('my',1.5,109.4,7.2,1.9),dict(t=round(T(S['tu'])-.55,3),d=1.6,lon=25,lat=24,k=.2)],
 negara=[dict(id=i,m=T(m),h=T(h),t=q) for i,m,h,q in [(826,7.9,16.9,26),(124,17.5,24.9,22),(682,26.0,33.4,18),(804,33.9,42.4,24),(643,33.7,42.4,12),(192,54.6,62.9,24),(364,63.6,70.4,22),(458,71.0,84.6,26),(458,5.5,7.5,14)]]
  +[dict(id=i,m=T(.3),h=T(5.2),t=8) for i in (826,124,804,643,192,364)]+[dict(id=i,m=T(85.3),h=99,t=8) for i in (826,124,804,643,192,364,458)],
 cakera=[dict(di=[74.9,34.63],r=44,isi=1,m=T(43.0),h=T(52.0)),dict(di=[54.6,28.4],r=78,m=T(64.2),h=T(70.4)),dict(di=[75,34.5],r=52,isi=1,m=T(.5),h=T(5.2)),dict(di=[75,34.5],r=52,isi=1,m=T(85.4),h=99)],
 garis=[dict(lengkung=[[-98,54],[-97,37.5],-.1],m=T(18.9),d=1.6,h=T(24.7),w='#16324f',px=20,anak=1),
  dict(titik=[[45.5,12.1],[43.35,12.6],[42.2,14.4],[40.3,17.6],[38.3,20.9],[36.3,24.4],[34.3,27.3]],m=T(26.1),d=1.7,h=T(33.3),w='#fbf4e2',px=12,putus=1)],
 titik=[dict(pts=titik,m=T(28.1),d=1.3,x=T(30.0),dx=1.1)])
pilih=[('7','UK: rokok'),('6','Kanada: tarif'),('5','Laut Merah'),('4','Ukraine–Rusia'),('3','Kashmir'),('2','Cuba'),('1','Iran')]
ta=round(T(S['tu'])-.1,3)
tutup=f'''      <div id="tutup" class="clip lapis" data-start="{ta}" data-duration="{round(D-ta,3)}" data-track-index="3">
        <div id="tanya" class="tebal"><div id="tanya1">PILIHAN ANDA:</div><div id="tanya2">1-7?</div></div>
        <div id="grid">{''.join(f'<div class="pil" id="pil{a}"><b class="tebal">{a}</b><span>{b}</span></div>' for a,b in pilih)}</div></div>
'''
CSS=open('gaya.css').read()
H=f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" /><title>7 Berita, 1 Soalan</title>
    <script src="assets/js/gsap.min.js"></script><script src="assets/js/peta.js"></script><script src="assets/js/atlas.js"></script>
    <style>
{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920" data-fps="30">
      <img id="kertas" src="assets/kertas.png" alt="" />
      <div id="peta" class="lapis" data-layout-allow-overflow><canvas id="atlas" data-layout-allow-overflow></canvas></div>
      <div id="cahaya" class="lapis"></div>
      <div id="salji" class="lapis"></div>
      <div id="pins" class="lapis" data-layout-allow-overlap data-layout-allow-overflow>
{pins}      </div>
      <audio id="suara" src="assets/suara.wav" data-start="{OF}" data-duration="90.8" data-track-index="9"></audio>
      <div id="buka" class="clip lapis" data-start="0" data-duration="{round(T(S['uk'])-.1,3)}" data-track-index="3">
        <div id="tajuk"><div id="tj1" class="tebal">7 BERITA</div><div id="tj2" class="tebal">1 SOALAN</div><div id="tj3">AWAL TAHUN 2027</div></div></div>
{hud}{kad}{tutup}      <div id="akaun" class="clip lapis" data-start="0" data-duration="{D}" data-track-index="7"><div id="akaun-nama">@penulis_berita_semasa</div></div>
      <div id="kapsyen" class="clip lapis tebal" data-start="0" data-duration="{D}" data-track-index="10" data-track-kind="captions">
{kap}      </div>
    </div>
    <script>
      const D={D}, CFG={json.dumps(cfg)};
      const tl=gsap.timeline({{paused:true}});
      function babak(s,a,b,ka,tk,tl_){{
        tl.fromTo("#hi-"+s,{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.35,ease:"power3.out"}},a+.02);
        tl.fromTo("#no-"+s,{{scale:1.7,rotation:-10}},{{scale:1,rotation:-3,duration:.28,ease:"power4.in"}},a+.1);
        tl.to("#hi-"+s,{{opacity:0,duration:.2}},b-.24);
        tl.fromTo("#ki-"+s,{{opacity:0,y:-46,rotation:-1.5}},{{opacity:1,y:0,rotation:0,duration:.4,ease:"power3.out"}},ka+.01);
        if(tk-ka>.5) tl.fromTo("#isi-"+s,{{opacity:0,y:20}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},tk-.05);
        if(tl_-ka>.5) tl.fromTo("#lab-"+s,{{scale:1}},{{scale:1.09,duration:.16,yoyo:true,repeat:1,ease:"power2.out"}},tl_-.05);
        tl.to("#ki-"+s,{{opacity:0,duration:.2}},b-.24);
      }}
      {chr(10).join('      '+x for x in js).strip()}
{open('gerak.js').read()}
      const jam={{t:0}};
      Atlas.mula(CFG);
      tl.to(jam,{{t:D,duration:D,ease:"none",onUpdate:()=>Atlas.lukis(jam.t)}},0);
      window.__hf=window.__hf||{{}}; window.__hf.buildReady=window.__hf.buildReady||{{}};
      Atlas.lukis(0);
      window.__timelines=window.__timelines||{{}}; window.__timelines["main"]=tl;
    </script>
  </body>
</html>
'''
open('index.html','w').write(H); print('siap',len(baris),'kapsyen')
