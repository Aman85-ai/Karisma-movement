"""Cover TikTok 1080x1920 (bahagian penting dalam y 240-1680). Guna: python3 cover/buat.py"""
import sys,subprocess; sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from bina import *
isi=('<div class="alas merah"></div>'+foto("f","tehran",40,300,1000,800,"",False,"35% 50%")
 +gbr("a","trump",-30,470,600)+gbr("b","mojtaba",560,420,560)+gbr("c","b1",250,215,600)
 +kertas("k",70,1445,940,140,'<div class="tajuk" style="font-size:78px;line-height:134px">AS + ISRAEL SERANG IRAN</div>',"hitam")
 +cop("c1",230,880,0,"PERANG",205)+cop("c2",150,1145,0,"KEMBALI",205)
 +kertas("t",60,215,330,100,'<div class="tajuk" style="font-size:54px;line-height:96px;color:#1c1a18">2 JAN 2027</div>')
 +'<div id="akaun" style="top:1610px">@penulis_berita_semasa</div>')
R='#f{transform:rotate(-2deg)}#a{transform:rotate(-3deg)}#b{transform:rotate(3deg)}#c{transform:rotate(-104deg) scale(.62)}#c1,#c2{transform:rotate(-4deg)}#k{transform:rotate(-1.5deg)}#t{transform:rotate(-4deg)}.cop{background:#fbf5e6}'
open('video/cover.tmp.html','w').write(f'<meta charset=utf-8><style>{CSS}{R}</style><body><div id="root">{isi}</div>')
subprocess.run(['node','-e',"const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.cwd()+'/video/cover.tmp.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'hasil/cover-perang-kembali.png'});await b.close()})()"],check=True)
import os; os.remove('video/cover.tmp.html')
