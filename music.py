import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:#111;border:2px solid #FF1493;border-radius:15px;padding:15px;margin:15px;text-align:center;color:#fff"><h3>🎥 EMPIRE MUSIC & VIDEO</h3><button id="musicBtn" onclick="toggleMusic()" style="background:#FF1493;color:#fff;border:none;padding:10px 20px;border-radius:10px;font-weight:bold">▶️ PLAY EMPIRE MUSIC 🎵</button><p style="font-size:13px;margin-top:10px">Watch Dev Empire on TikTok / YouTube!</p><a href="https://www.tiktok.com" target="_blank" style="background:#000;color:#fff;border:1px solid #fff;padding:8px 15px;border-radius:10px;text-decoration:none;display:inline-block;margin:3px">🎵 TikTok</a><a href="https://www.youtube.com" target="_blank" style="background:#FF0000;color:#fff;padding:8px 15px;border-radius:10px;text-decoration:none;display:inline-block;margin:3px">▶️ YouTube</a></div>'
script='<script>let audio=null;let playing=false;function toggleMusic(){if(!audio){audio=new Audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3");audio.loop=true;}if(!playing){audio.play();document.getElementById("musicBtn").textContent="⏸️ PAUSE MUSIC";playing=true;}else{audio.pause();document.getElementById("musicBtn").textContent="▶️ PLAY EMPIRE MUSIC 🎵";playing=false;}}</script>'
if "EMPIRE MUSIC" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Music Added!")
