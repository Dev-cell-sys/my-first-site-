import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
if "DEV EMPIRE" not in t:
    t=t.replace("Dev Empire","DEV EMPIRE")
# Add Empire banner after <body
banner='<div style="background:linear-gradient(90deg,#FFD700,#FF6B00);color:black;padding:12px;text-align:center;font-weight:bold;font-size:18px">👑 WELCOME TO DEV EMPIRE - 100 GAMES - BUILT BY DEV, AGE 15, BAUCHI 🇳🇬 👑</div>'
if "WELCOME TO DEV EMPIRE" not in t:
    t=t.replace("<body",banner+"<body",1)
p.write_text(t)
print("Empire Banner Added!")
