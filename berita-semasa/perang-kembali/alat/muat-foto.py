"""Muat turun foto asal (Wikimedia Commons, Unsplash, White House) ke foto/asal/ (tidak di-commit)."""
import hashlib,subprocess,urllib.parse,os,time
F={'mojtaba':'Portrait_of_Mojtaba_Khamenei.jpg',
'b1b':'B-1B_over_the_pacific_ocean.jpg','moab':'MOAB_bomb.jpg','misil':'Great_Prophet_XVII_-_Ballistic_missile_tests_(10).jpg',

}
LAIN={
 "eisenkot": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/b0/Gadi_Eisenkot_2_%28cropped2%29.jpg/960px-Gadi_Eisenkot_2_%28cropped2%29.jpg",
 "dubai": "https://images.unsplash.com/flagged/photo-1559717201-fbb671ff56b7?w=1600&fm=jpg&q=85",
 "tehran": "https://images.unsplash.com/photo-1653152824531-e4ce84ee7bcc?w=1600&fm=jpg&q=85",
 "telaviv": "https://images.unsplash.com/photo-1544971587-b842c27f8e14?w=1600&fm=jpg&q=85",
 "mashhad": "https://images.unsplash.com/photo-1597423859943-f441f74f2ff4?w=1600&fm=jpg&q=85",
 "trump": "https://www.whitehouse.gov/wp-content/uploads/2025/01/Donald-J-Trump.jpg"
}
for k,u in LAIN.items():
    if not os.path.exists(f'foto/asal/{k}.jpg'): subprocess.run(['curl','-sSf','-A','image-research/1.0','-o',f'foto/asal/{k}.jpg',u])
for k,n in F.items():
    o=f'foto/asal/{k}.jpg'
    if os.path.exists(o): continue
    h=hashlib.md5(n.encode()).hexdigest()
    u=f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(n)}'
    c=subprocess.run(['curl','-sS','-f','-m','60','-A','image-research/1.0','-o',o,u],capture_output=True,text=True); print(k,c.returncode,c.stderr.strip()); time.sleep(60)
