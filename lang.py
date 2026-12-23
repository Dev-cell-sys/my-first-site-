import pathlib
p=pathlib.Path("index.html")
t=p.read_text()
box='<div style="background:#fff;color:#000;border-radius:15px;padding:15px;margin:15px;text-align:center"><h3>🌐 CHOOSE YOUR LANGUAGE</h3><div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap"><button onclick="setLang(\'hausa\')" style="background:#008751;color:#fff;border:none;padding:10px;border-radius:10px;font-weight:bold">Hausa 🇳🇬</button><button onclick="setLang(\'yoruba\')" style="background:#FFD700;color:#000;border:none;padding:10px;border-radius:10px;font-weight:bold">Yoruba 🇳🇬</button><button onclick="setLang(\'igbo\')" style="background:#FF0000;color:#fff;border:none;padding:10px;border-radius:10px;font-weight:bold">Igbo 🇳🇬</button><button onclick="setLang(\'english\')" style="background:#000;color:#fff;border:none;padding:10px;border-radius:10px;font-weight:bold">English 🇬🇧</button><button onclick="setLang(\'french\')" style="background:#0000FF;color:#fff;border:none;padding:10px;border-radius:10px;font-weight:bold">French 🇫🇷</button></div><p id="langMsg" style="font-weight:bold;margin-top:10px;font-size:16px">Welcome to Dev Empire! 👑</p></div>'
script='<script>function setLang(l){let msgs={"hausa":"Barka da zuwa Dev Empire! 👑 Ka yi nasara!","yoruba":"Kaabo si Dev Empire! 👑 O se!","igbo":"Ndewo na Dev Empire! 👑 I meela!","english":"Welcome to Dev Empire! 👑 You are a King!","french":"Bienvenue à Dev Empire! 👑 Tu es un Roi!"};document.getElementById("langMsg").textContent=msgs[l];localStorage.setItem("empireLang",l);}</script>'
if "CHOOSE YOUR LANGUAGE" not in t:
    t=t.replace("</body>",box+script+"</body>")
    p.write_text(t)
print("Languages Added!")
