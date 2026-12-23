import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
btn='<div style="text-align:center;margin:15px"><a href="https://wa.me/?text=🎮%20Play%20101%20Games%20for%20FREE!%20👑%20DEV%20EMPIRE%20by%20Dev%20Age%2015%20Bauchi%20🇳🇬%20https://dev-cell-sys.github.io/my-first-site-/" style="background:#25D366!important;color:#fff!important;padding:15px 25px;border-radius:25px;display:inline-block">📤 SHARE ON WHATSAPP</a></div>'
if "SHARE ON WHATSAPP" not in t:
    t=t.replace("</body>",btn+"</body>")
    p.write_text(t)
print("Share Added!")
