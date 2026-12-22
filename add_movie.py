t=open('movie.html').read()
new='''<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🦁</div><h3>Lion King</h3><p>⭐ 9.3 • Adventure</p><button onclick="watch('Lion King')" style="padding:10px 20px;border-radius:15px;border:none;background:#e50914;color:#fff;font-weight:bold">▶️ WATCH</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🥷</div><h3>Ninja Boy</h3><p>⭐ 8.7 • Action</p><button onclick="watch('Ninja Boy')" style="padding:10px 20px;border-radius:15px;border:none;background:#e50914;color:#fff;font-weight:bold">▶️ WATCH</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🐉</div><h3>Dragon Fire</h3><p>⭐ 9.0 • Fantasy</p><button onclick="watch('Dragon Fire')" style="padding:10px 20px;border-radius:15px;border:none;background:#e50914;color:#fff;font-weight:bold">▶️ WATCH</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🕵️</div><h3>Detective Dev</h3><p>⭐ 8.5 • Mystery</p><button onclick="watch('Detective Dev')" style="padding:10px 20px;border-radius:15px;border:none;background:#e50914;color:#fff;font-weight:bold">▶️ WATCH</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🏎️</div><h3>Fast Cars</h3><p>⭐ 8.9 • Racing</p><button onclick="watch('Fast Cars')" style="padding:10px 20px;border-radius:15px;border:none;background:#e50914;color:#fff;font-weight:bold">▶️ WATCH</button></div>
<div style="background:#222;padding:15px;border-radius:20px"><div style="font-size:50px">🧟</div><h3>Zombie Town</h3><p>⭐ 7.8 • Horror</p><button onclick="watch('Zombie Town')" style="padding:10px 20px;border-radius:15px;border:none;background:#e50914;color:#fff;font-weight:bold">▶️ WATCH</button></div>
</div>
<br><p id="now"'''
t=t.replace('</div>\n<br><p id="now"', new, 1)
open('movie.html','w').write(t)
print('6 more movies! Total 12!')
