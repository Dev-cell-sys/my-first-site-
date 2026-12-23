import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
# Add Arabic Button
t=t.replace(
    '<button onclick="setLang(\'french\')"',
    '<button onclick="setLang(\'arabic\')" style="background:#006C35;color:#fff;border:none;padding:10px;border-radius:10px;font-weight:bold">Arabic 🕌</button><button onclick="setLang(\'french\')"'
)
# Add Arabic Message
t=t.replace(
    '"french":"Bienvenue',
    '"arabic":"أهلاً بك في إمبراطورية ديف! 👑 أنت ملك!","french":"Bienvenue'
)
p.write_text(t)
print("Arabic Added!")
