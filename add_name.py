import pathlib
p = pathlib.Path("index.html")
t = p.read_text()
banner = '<div style="background:linear-gradient(90deg,#ff6b00,#ffcc00);color:#fff;padding:20px;border-radius:20px;text-align:center;margin:10px"><h1 style="margin:0;font-size:32px">👑 WELCOME TO DEV\'S WEBSITE!</h1><p style="margin:5px;font-size:18px">Made by <b>Dev</b> from Makama New Extension, Bauchi 🔥</p><p style="margin:0">30 Apps | Bauchi Best Developer 💪</p></div>'
if "WELCOME TO DEV" not in t:
    t = t.replace("<body", banner + "<body", 1) if "<body" in t else banner + t
    # Actually put after body tag
    t = t.replace(banner + "<body", "<body" + banner, 1)
    p.write_text(t)
    print("Name added!")
else:
    print("Already added!")
