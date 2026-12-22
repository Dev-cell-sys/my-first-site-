import re
t=open('index.html').read()
links=re.findall(r'<a[^>]*href="([^"]+\.html)"[^>]*>(.*?)</a>', t)
links=list(dict.fromkeys(links))
def sec(title, keys):
    out=f"<h2 style='text-align:left;margin:25px 10px 10px'>{title}</h2><div style='display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:0 10px'>"
    found=False
    for href,txt in links:
        if any(k in href.lower() for k in keys):
            out+=f'<a href="{href}" style="background:#222;color:#fff;padding:15px;border-radius:15px;text-decoration:none">{txt}</a>'
            found=True
    out+="</div>"
    return out if found else ""
# Keep search + header from old page, then sections
head=t.split('<a ')[0]
new=head
new+=sec("👑 VS DAN",["rps","coin","tictactoe","lucky","dice"])
new+=sec("🎮 ACTION",["snake","flappy","dino","jump","run","car","shoot"])
new+=sec("🧩 PUZZLE & BRAIN",["memory","quiz","math","word","guess"])
new+=sec("🎲 ALL GAMES",[".html"])
new+="<br><br><a href='fans.html' style='color:#fff'>👥 Fans</a></body></html>"
open('index.html','w').write(new)
print("ARRANGED! ✅")
