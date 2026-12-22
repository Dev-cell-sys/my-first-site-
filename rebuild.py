import pathlib, glob
files = sorted([f for f in glob.glob('*.html') if f not in ['index.html']])
cards = ""
for f in files:
    name = f.replace('.html','').replace('-',' ').title()
    cards += f'<a href="{f}" style="background:#222;color:#fff;text-decoration:none;padding:30px 10px;border-radius:25px;font-size:20px;font-weight:bold;border:1px solid #444;display:flex;align-items:center;justify-content:center;min-height:80px">{name} ▶️</a>\n'
html = f"""<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dev Game Center</title></head>
<body style="background:#111;color:#fff;text-align:center;font-family:sans-serif;margin:0;padding:25px 15px">
<div style="font-size:50px">🎮</div>
<h1>Dev<br>Game Center</h1>
<p style="background:#00e5a0;color:#000;display:inline-block;padding:8px 18px;border-radius:20px;font-weight:bold">👑 First Player: Dan Gwallaga</p>
<p style="color:#aaa">{len(files)} Games - Pick One & Play!</p>
<div style="display:grid;grid-template-columns:repeat(2,1fr);gap:15px;max-width:600px;margin:20px auto">{cards}</div>
<p style="color:#888">Made with ❤️ by Dan Gwallaga</p>
</body></html>"""
pathlib.Path('index.html').write_text(html)
print(f"Done! {len(files)} games")
