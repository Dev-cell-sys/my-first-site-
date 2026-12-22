t=open('music.html').read()
new='''<div style="background:#282828;padding:15px;border-radius:20px"><div style="font-size:50px">🎧</div><h3>Night Drive</h3><p>City Lights • 3:10</p><button onclick="play('Night Drive')" style="padding:10px 20px;border-radius:20px;border:none;background:#1db954;font-weight:bold">▶️ PLAY</button></div>
<div style="background:#282828;padding:15px;border-radius:20px"><div style="font-size:50px">🔥</div><h3>Fire Song</h3><p>Hot Boy • 2:55</p><button onclick="play('Fire Song')" style="padding:10px 20px;border-radius:20px;border:none;background:#1db954;font-weight:bold">▶️ PLAY</button></div>
<div style="background:#282828;padding:15px;border-radius:20px"><div style="font-size:50px">🌙</div><h3>Moonlight</h3><p>Soft Voice • 4:05</p><button onclick="play('Moonlight')" style="padding:10px 20px;border-radius:20px;border:none;background:#1db954;font-weight:bold">▶️ PLAY</button></div>
<div style="background:#282828;padding:15px;border-radius:20px"><div style="font-size:50px">⚡</div><h3>Electric</h3><p>DJ Power • 3:30</p><button onclick="play('Electric')" style="padding:10px 20px;border-radius:20px;border:none;background:#1db954;font-weight:bold">▶️ PLAY</button></div>
<div style="background:#282828;padding:15px;border-radius:20px"><div style="font-size:50px">💃</div><h3>Dance Floor</h3><p>Party Crew • 3:15</p><button onclick="play('Dance Floor')" style="padding:10px 20px;border-radius:20px;border:none;background:#1db954;font-weight:bold">▶️ PLAY</button></div>
<div style="background:#282828;padding:15px;border-radius:20px"><div style="font-size:50px">🙏</div><h3>Gospel Praise</h3><p>Choir • 4:20</p><button onclick="play('Gospel Praise')" style="padding:10px 20px;border-radius:20px;border:none;background:#1db954;font-weight:bold">▶️ PLAY</button></div>
</div>
<br><p id="now"'''
t=t.replace('</div>\n<br><p id="now"', new, 1)
open('music.html','w').write(t)
print('6 more songs! Total 12!')
