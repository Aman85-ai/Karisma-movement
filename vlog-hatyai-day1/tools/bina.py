"""Jana index.html vlog Hat Yai Day 1. Ubah SHOTS / LABELS di sini, kemudian: python3 tools/bina.py"""
X = 0.4  # tempoh crossfade (saat)
# (id, fail, jenis, tempoh, media_start, gerakan)
SHOTS = [
    ("atrium", "v9498_atrium.mp4", "v", 5.2, 0.4, "in"),
    ("kuih",   "v9480_kuih.mp4",   "v", 4.0, 0.8, "out"),
    ("ketam1", "p9482_ketam.jpg",  "p", 2.4, 0, "in"),
    ("ketam2", "p9485_ketam.jpg",  "p", 2.2, 0, "up"),
    ("daging", "p9486_daging.jpg", "p", 2.4, 0, "out"),
    ("cincau", "p9488_cincau.jpg", "p", 2.2, 0, "in"),
    ("toro",   "p9490_toro.jpg",   "p", 2.2, 0, "out"),
    ("torov",  "v9491_toro.mp4",   "v", 3.6, 0.4, "in"),
    ("fries",  "v_fries.mp4",      "v", 2.8, 0.6, "out"),
    ("donutv", "v9492_donut.mp4",  "v", 3.4, 0.3, "in"),
    ("donut",  "p9493_donut.jpg",  "p", 2.2, 0, "up"),
    ("mochi",  "p9495_mochi.jpg",  "p", 2.8, 0, "pan"),
    ("afteryou","p9496_afteryou.jpg","p", 2.4, 0, "in"),
    ("mochi1", "v_mochi1.mp4",     "v", 2.8, 0.8, "out"),
    ("mochi2", "v_mochi2.mp4",     "v", 3.2, 0.6, "in"),
    # Babak malam: makan malam di Bangloh (17:36 - 17:57)
    ("lif",    "p9511_lif.jpg",    "p", 2.8, 0, "outsoft"),
    ("bangloh","p9512_bangloh.jpg","p", 2.6, 0, "pan2"),
    ("masuk",  "v9513_masuk.mp4",  "v", 3.2, 0.6, "in"),
    ("dalam",  "v9514_dalam.mp4",  "v", 3.0, 1.2, "out"),
    ("teh",    "v_tehtarik.mp4",   "v", 2.6, 1.0, "in"),
    ("makan",  "p9520_makan.jpg",  "p", 2.4, 0, "up"),
    ("hidangan","v9521_hidangan.mp4","v", 5.2, 0.3, "in"),
]
starts, t = [], 0.0
for s in SHOTS:
    starts.append(round(t, 2)); t += s[3] - X
TOTAL = round(starts[-1] + SHOTS[-1][3], 2)
S = {s[0]: st for s, st in zip(SHOTS, starts)}
# label kecil: (id, teks, mula, tempoh)
LABELS = [
    ("lb_welcome", "Welcome to Hat Yai", 3.1, 2.3),
    ("lb_explore", "Exploring Hat Yai", S["kuih"] + 0.4, 3.2),
    ("lb_food", "Food Hunting", S["ketam1"] + 0.3, 3.4),
    ("lb_enjoy", "Enjoying the Trip", S["lif"] + 0.3, 2.4),
    ("lb_dinner", "Dinner Time", S["bangloh"] + 0.3, 3.2),
]
END_START = round(TOTAL - 2.6, 2)

def media(i, s, st):
    id_, f, k, d, ms, _ = s
    if k == "v":
        aud = 'data-has-audio="true" data-volume="1" data-fade-in="0.3" data-fade-out="0.3"' if not f.startswith("v_") else "muted"
        el = f'<video id="{id_}" class="clip" src="assets/{f}" data-start="{st}" data-duration="{d}" data-media-start="{ms}" data-track-index="{i%2}" playsinline {aud}></video>'
    else:
        cls = {"pan":"pan","pan2":"pan","outsoft":"lif"}.get(s[5], "")
        el = f'<img id="{id_}" class="clip {cls}" src="assets/{f}" alt="" data-start="{st}" data-duration="{d}" data-track-index="{i%2}" />'
    return f'      <div class="shot" id="w_{id_}" style="z-index:{i+1}">\n        {el}\n      </div>'

def motion(i, s, st):
    id_, _, _, d, _, mv = s
    w = f"#w_{id_}"; out = []
    if i > 0:
        out.append(f'tl.fromTo("{w}", {{opacity:0}}, {{opacity:1, duration:{X}, ease:"sine.inOut"}}, {st});')
    sel = f"#{id_}"
    if mv == "in":   out.append(f'tl.fromTo("{sel}", {{scale:1.0}}, {{scale:1.10, duration:{d}, ease:"none"}}, {st});')
    if mv == "out":  out.append(f'tl.fromTo("{sel}", {{scale:1.12}}, {{scale:1.0, duration:{d}, ease:"none"}}, {st});')
    if mv == "up":   out.append(f'tl.fromTo("{sel}", {{scale:1.14, y:70}}, {{scale:1.14, y:-70, duration:{d}, ease:"none"}}, {st});')
    if mv == "outsoft": out.append(f'tl.fromTo("{sel}", {{scale:1.06}}, {{scale:1.0, duration:{d}, ease:"none"}}, {st});')
    if mv == "pan2": out.append(f'tl.fromTo("{sel}", {{x:-300}}, {{x:-880, duration:{d}, ease:"sine.inOut"}}, {st});')
    if mv == "pan":  out.append(f'tl.fromTo("{sel}", {{x:-260}}, {{x:-1220, duration:{d}, ease:"sine.inOut"}}, {st});')
    return "      " + "\n      ".join(out)

shots_html = "\n".join(media(i, s, st) for i, (s, st) in enumerate(zip(SHOTS, starts)))
labels_html = "\n".join(
    f'      <div id="{lid}" class="clip label{' low' if lid=='lb_dinner' else ''}" data-start="{round(a,2)}" data-duration="{d}" data-track-index="3" data-track-kind="graphics"><span class="dot"></span><span class="lt">{txt}</span></div>'
    for lid, txt, a, d in LABELS)
labels_js = "\n".join(
    f'      tl.fromTo("#{lid} .lt, #{lid} .dot", {{y:40, opacity:0, filter:"blur(8px)"}}, {{y:0, opacity:1, filter:"blur(0px)", duration:0.55, ease:"power3.out", stagger:0.05}}, {round(a+0.05,2)});\n'
    f'      tl.fromTo("#{lid}", {{opacity:0}}, {{opacity:1, duration:0.3}}, {round(a,2)});\n'
    f'      tl.to("#{lid}", {{opacity:0, y:-20, duration:0.35, ease:"power2.in"}}, {round(a+d-0.4,2)});'
    for lid, txt, a, d in LABELS)
motion_js = "\n".join(motion(i, s, st) for i, (s, st) in enumerate(zip(SHOTS, starts)))

FLAG = '<span class="flag"><i class="r"></i><i class="w"></i><i class="b"></i><i class="w"></i><i class="r"></i></span>'

html = f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; font-family: "Inter", sans-serif; }}
      .shot {{ position: absolute; inset: 0; overflow: hidden; opacity: 1; }}
      .shot video, .shot img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .shot img.lif {{ object-position: 66% 50%; transform-origin: 66% 50%; }}
      .shot img.pan {{ width: auto; height: 1920px; left: 0; object-fit: initial; }}
      .flag {{ display: inline-flex; flex-direction: column; width: 84px; height: 56px; border-radius: 8px; overflow: hidden; vertical-align: middle; box-shadow: 0 4px 14px rgba(0,0,0,.35); }}
      .flag i {{ display: block; width: 100%; }}
      .flag .r {{ background: #a51931; flex: 1; }} .flag .w {{ background: #f4f5f8; flex: 1; }} .flag .b {{ background: #2d2a4a; flex: 2; }}
      .card {{ position: absolute; left: 90px; right: 90px; padding: 46px 40px 50px; border-radius: 36px;
               background: rgba(10,10,12,.62); color: #fff; text-align: center; z-index: 50; }}
      #title {{ top: 330px; }}
      #title .day .tw {{ display: inline-block; }}
      #title .day {{ font-weight: 900; font-size: 190px; line-height: .95; letter-spacing: -4px; }}
      #title .trip {{ margin-top: 18px; font-weight: 700; font-size: 70px; letter-spacing: 3px; }}
      #title .trip .tw {{ display: inline-block; margin-right: 22px; }}
      #title .sub {{ margin-top: 26px; font-weight: 400; font-size: 40px; letter-spacing: 6px; text-transform: uppercase; color: #f1d9a6; }}
      #endcard {{ top: 360px; }}
      #endcard .l1 {{ font-weight: 900; font-size: 150px; line-height: .95; letter-spacing: -3px; }}
      #endcard .l2 {{ margin-top: 20px; white-space: nowrap; font-weight: 700; font-size: 56px; letter-spacing: 3px; }}
      #endcard .l3 {{ margin-top: 22px; font-weight: 400; font-size: 40px; letter-spacing: 6px; text-transform: uppercase; color: #f1d9a6; }}
      #endcard .tw {{ display: inline-block; margin-right: 18px; }}
      #title .day .tw, #endcard .l1 .tw {{ margin-right: 44px; }} #title .day .tw:last-child, #endcard .l1 .tw:last-child {{ margin-right: 0; }}
      .label {{ position: absolute; left: 90px; top: 300px; z-index: 50; display: flex; align-items: center;
                padding: 22px 40px 24px 32px; border-radius: 999px; background: rgba(10,10,12,.62); }}
      .label.low {{ top: 700px; }}
      .label .dot {{ width: 20px; height: 20px; border-radius: 50%; background: #f1d9a6; margin-right: 22px; }}
      .label .lt {{ color: #fff; font-weight: 700; font-size: 54px; letter-spacing: 1px; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{shots_html}

      <div id="title" class="clip card" data-start="0" data-duration="3.0" data-track-index="2" data-track-kind="graphics">
        <div class="day"><span class="tw">DAY</span><span class="tw">1</span></div>
        <div class="trip"><span class="tw">TRIP</span><span class="tw">TO</span><span class="tw">HAT</span><span class="tw">YAI</span>{FLAG}</div>
        <div class="sub">Perjalanan bermula</div>
      </div>
{labels_html}
      <div id="endcard" class="clip card" data-start="{END_START}" data-duration="{round(TOTAL-END_START,2)}" data-track-index="2" data-track-kind="graphics">
        <div class="l1"><span class="tw">DAY</span><span class="tw">1</span></div>
        <div class="l2"><span class="tw">HAT</span><span class="tw">YAI</span><span class="tw">TRAVEL</span><span class="tw">VLOG</span>{FLAG}</div>
        <div class="l3">See you on Day 2</div>
      </div>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{motion_js}
      // Tajuk pembuka: kad statik dari frame 0 (thumbnail), perkataan naik halus
      tl.fromTo("#title", {{scale:1.0}}, {{scale:1.04, duration:2.55, ease:"none"}}, 0);
      tl.to("#title", {{opacity:0, y:-30, duration:0.4, ease:"power2.in"}}, 2.55);
{labels_js}
      tl.fromTo("#endcard", {{opacity:0}}, {{opacity:1, duration:0.4}}, {END_START});
      tl.fromTo("#endcard .l1, #endcard .l2, #endcard .l3", {{y:50, opacity:0, filter:"blur(10px)"}}, {{y:0, opacity:1, filter:"blur(0px)", duration:0.6, ease:"power3.out", stagger:0.15}}, {END_START + 0.1});
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
'''
open("index.html", "w").write(html)
print("TOTAL", TOTAL, "END", END_START)
