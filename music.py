import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:#111;color:#fff;border:2px solid #00FF00;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🎵 EMPIRE MUSIC - VIBES!</h3><p id="nowPlaying">🎧 Press Play - Feel the Vibe!</p><div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap"><button onclick="playSong(\'Afrobeats - Empire Anthem 🇳🇬\')" style="background:#00FF00;color:#000;border:none;padding:10px;border-radius:10px;font-weight:bold">🇳🇬 Afrobeats</button><button onclick="playSong(\'Amapiano - Lagos Nights 🇿🇦\')" style="background:#FFD700;color:#000;border:none;padding:10px;border-radius:10px;font-weight:bold">🇿🇦 Amapiano</button><button onclick="playSong(\'Hip Hop - King Flow 👑\')" style="background:#FF0000;color:#fff;border:none;padding:10px;border-radius:10px;font-weight:bold">👑 Hip Hop</button><button onclick="playSong(\'Gospel - Blessing 🙏\')" style="background:#fff;color:#000;border:none;padding:10px;border-radius:10px;font-weight:bold">🙏 Gospel</button></div><p style="font-size:11px;color:#aaa;margin-top:8px">Music dey play for your mind - Dance! 💃🕺</p></div>'
script='<script>function playSong(song){document.getElementById("nowPlaying").textContent="🎵 NOW PLAYING: "+song+" - Turn up! 🔥";let c=parseInt(localStorage.getItem("coins")||0)+5;localStorage.setItem("coins",c);alert("🎵 Now Playing: "+song+"\\nYou get +5 Coins for vibing! 💃");}</script>'
if "EMPIRE MUSIC" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Music Added!")
