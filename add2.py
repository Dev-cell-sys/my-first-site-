import pathlib
p = pathlib.Path('index.html')
h = p.read_text()
if 'leaderboard.html' not in h:
    card = '<a href="leaderboard.html" style="background:linear-gradient(135deg,#FFD700,#FF8C00);color:#000;text-decoration:none;border-radius:25px;overflow:hidden;display:block"><div style="padding:30px 16px;font-size:28px">🏆</div><div style="padding:16px;font-size:20px;font-weight:bold;background:#222;color:#fff">Leaderboard ▶️</div></a>'
    h = h.replace('</div><div style="margin-top:30px', '</div>' + card + '<div style="margin-top:30px')
    if 'leaderboard.html' not in h:
        h = h.replace('</div><div', '</div>' + card + '<div', 1)
    p.write_text(h)
    print('Added Leaderboard!')
else:
    print('Already there!')
